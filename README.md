# 🎯 CareerMatch AI

An AI-powered CV and Job Matching Assistant built with Python, Streamlit, and Groq.

## 💡 Problem

Job seekers often apply for jobs without knowing how well their CV matches the job requirements.

CareerMatch AI analyzes a CV against a specific job description and provides actionable insights before the candidate applies.

## 🚀 Features

- Upload CV PDF
- Paste job description
- AI-powered CV analysis
- Match score from 0–100
- Application recommendation
- Matching skills
- Missing skills
- ATS keywords
- Experience gaps
- CV improvement suggestions
- Improved CV bullet example
- Interview questions
- Structured JSON output

## 🧠 AI Approach

The application uses prompt engineering to compare the candidate's CV with the job description.

The AI is instructed not to invent candidate experience or qualifications.

The output is generated as JSON and validated using Pydantic.

## 🛠️ Tech Stack

- Python
- Streamlit
- Groq API
- Llama 3.3 70B
- Pydantic
- PyPDF
- python-dotenv
- Structured JSON
- Prompt Engineering

## 📁 Project Structure

CareerMatch-AI/

├── app.py
├── analyzer.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

## ⚙️ Installation

Create a virtual environment:

```bash
python -m venv venv