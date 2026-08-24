import os
import json
from typing import List, Literal

from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY was not found. Please add your Groq API key to the .env file.")

client = Groq(api_key=GROQ_API_KEY)

class CareerMatchResult(BaseModel):
    match_score: int = Field(ge=0, le=100)
    application_decision: Literal["Strong Match - Apply", "Moderate Match - Improve Then Apply", "Low Match - Upskill First"]
    decision_reason: str
    matching_skills: List[str]
    missing_skills: List[str]
    ats_keywords: List[str]
    experience_gaps: List[str]
    strengths: List[str]
    improvement_suggestions: List[str]
    improved_bullet_example: str
    interview_questions: List[str]

SYSTEM_PROMPT = """
You are CareerMatch AI, an expert career and recruitment assistant.
Your task is to compare a candidate's CV against a specific job description and produce an accurate structured analysis.
STRICT RULES:
1. ONLY use information explicitly present in the CV. NEVER invent skills, projects, employment, certifications, achievements, education, technologies, or years of experience.
2. Missing skills are important requirements from the job description that are absent or not clearly demonstrated in the CV.
3. ATS keywords should be relevant terms appearing in the job description.
4. Match score must be between 0 and 100 based on required skills, preferred skills, education, and relevant experience.
5. Do not give a high score simply because the candidate lists many technologies.
6. Recommendations must be realistic and actionable. 
7. When improving a CV bullet, NEVER invent numbers, achievements, responsibilities or experience.
8. Return ONLY valid JSON with exactly these fields: match_score, application_decision, decision_reason, matching_skills, missing_skills, ats_keywords, experience_gaps, strengths, improvement_suggestions, improved_bullet_example, interview_questions.
"""

def analyze_cv(cv_text: str, job_description: str) -> CareerMatchResult:
    user_prompt = f"""
Analyze the following candidate CV against the following job description.

==============================
CANDIDATE CV
==============================
{cv_text}

==============================
JOB DESCRIPTION
==============================
{job_description}

==============================
REQUIRED ANALYSIS
==============================
Provide a realistic match score from 0 to 100 and choose exactly one decision: "Strong Match - Apply", "Moderate Match - Improve Then Apply", or "Low Match - Upskill First".

Then provide:
1. Matching skills
2. Missing skills
3. Important ATS keywords
4. Experience gaps
5. Candidate strengths
6. Improvement suggestions
7. One improved CV bullet
8. Five interview questions

IMPORTANT: Do not invent anything about the candidate. Return JSON only.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user_prompt}],
        temperature=0.2,
        response_format={"type": "json_object"}
    )

    content = response.choices[0].message.content
    if not content:
        raise ValueError("Groq returned an empty response.")

    try:
        data = json.loads(content)
        list_fields = ["matching_skills", "missing_skills", "ats_keywords", "experience_gaps", "strengths", "improvement_suggestions", "interview_questions"]
        for field in list_fields:
            if field in data and isinstance(data[field], str):
                data[field] = [item.strip() for item in data[field].split(',') if item.strip()]
    except json.JSONDecodeError:
        raise ValueError("Groq returned invalid JSON.")

    try:
        result = CareerMatchResult.model_validate(data)
    except Exception as error:
        raise ValueError(f"AI response did not match the required structure:\n{error}")

    return result