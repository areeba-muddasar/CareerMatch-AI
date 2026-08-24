import streamlit as st
from pypdf import PdfReader
from analyzer import analyze_cv
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# LIGHT PINK THEME
# =========================================================
st.set_page_config(
    page_title="CareerMatch AI",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed"  # Welcome screen par sidebar hide
)

# =========================================================
# WELCOME SCREEN (Center)
# =========================================================
if "app_opened" not in st.session_state:
    st.session_state.app_opened = False

if not st.session_state.app_opened:
    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #FDF2F8 0%, #FCE7F3 50%, #FBCFE8 100%) !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style="text-align: center; margin-top: 200px;">
        <h1 style="font-size: 90px; font-weight: 900; color: #1E293B;">💼 CareerMatch AI</h1>
        <p style="font-size: 28px; color: #EC4899; margin-top: 20px;">Your Intelligent Career Companion</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sirf 1 button jo center mein hai
    if st.button("🚀 Open App", key="open_app_btn", use_container_width=True):
        st.session_state.app_opened = True
        st.rerun()
    
    st.stop()  # Main app yahan tak hi rukega

# =========================================================
# MAIN APP (After clicking Open App)
# =========================================================

# =========================================================
# THEME CSS
# =========================================================
st.markdown("""
    <style>
    /* BACKGROUND */
    .stApp {
        background: linear-gradient(135deg, #FDF2F8 0%, #FCE7F3 50%, #FBCFE8 100%) !important;
        font-family: 'Inter', 'Segoe UI', sans-serif;
    }
    
    /* SIDEBAR */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #FBCFE8 0%, #F9A8D4 100%) !important;
        border-right: 1px solid rgba(0,0,0,0.1) !important;
    }
    
    .sidebar-title {
        color: #DB2777 !important;
        font-size: 26px;
        font-weight: 900;
        letter-spacing: -0.5px;
        margin-bottom: 30px;
        padding-left: 10px;
        text-shadow: 0 2px 4px rgba(255,255,255,0.5);
    }
    
    .sidebar-footer {
        color: #DB2777 !important;
        font-size: 12px;
        text-align: center;
        margin-top: 30px;
    }
    
    /* SIDEBAR BUTTONS */
    section[data-testid="stSidebar"] .stButton > button {
        background: #EC4899 !important;
        color: #FFFFFF !important;
        border: 1px solid #EC4899 !important;
        border-radius: 12px;
        padding: 12px 16px;
        font-size: 15px;
        font-weight: 800;
        transition: all 0.3s ease;
        margin-bottom: 10px;
        width: 100%;
        text-align: left;
    }
    section[data-testid="stSidebar"] .stButton > button:hover {
        background: #F472B6 !important;
        color: #FFFFFF !important;
        border: 1px solid #F472B6 !important;
        transform: scale(1.02);
        box-shadow: 0 4px 20px rgba(244, 114, 182, 0.4);
    }
    
    section[data-testid="stSidebar"] .stButton > button p,
    section[data-testid="stSidebar"] .stButton > button span,
    section[data-testid="stSidebar"] .stButton > button div {
        color: #FFFFFF !important;
    }
    
    /* MAIN PAGE BUTTONS */
    .stButton > button {
        background: #EC4899 !important;
        color: #FFFFFF !important;
        border: 1px solid #EC4899 !important;
        border-radius: 12px;
        padding: 12px 20px;
        font-size: 15px;
        font-weight: 700;
        transition: all 0.3s ease;
        width: 100%;
    }
    .stButton > button:hover {
        background: #F472B6 !important;
        color: #FFFFFF !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 20px rgba(244, 114, 182, 0.4);
    }
    
    /* ALL TEXT */
    h1, h2, h3, h4, h5, h6, p, li, span, label, div, strong, em {
        color: #1E293B !important;
    }
    
    /* HERO SECTION */
    .hero-section {
        text-align: center;
        margin-top: 40px;
        margin-bottom: 40px;
        padding: 50px;
        background: #FFFFFF !important;
        border-radius: 30px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.05);
        border: 1px solid rgba(0,0,0,0.05);
    }
    
    .hero-title {
        font-size: 80px;
        font-weight: 900;
        color: #1E293B !important;
        letter-spacing: -3px;
        margin-bottom: 10px;
    }
    
    .hero-subtitle {
        font-size: 28px;
        color: #EC4899 !important;
        font-weight: 400;
        margin-bottom: 20px;
    }
    
    /* DASHBOARD STATS */
    .stat-card {
        background: #FFFFFF !important;
        padding: 20px;
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.05);
        text-align: center;
        margin-bottom: 20px;
        border: 1px solid rgba(0,0,0,0.05);
    }
    .stat-number {
        font-size: 48px;
        font-weight: 900;
        color: #EC4899 !important;
    }
    .stat-label {
        font-size: 16px;
        font-weight: 600;
        color: #1E293B !important;
        margin-top: 5px;
    }
    
    /* STEP CARDS */
    .card {
        background: #FFFFFF !important;
        padding: 30px;
        border-radius: 24px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.05);
        text-align: center;
        transition: all 0.4s ease;
        height: 300px;
        border: 1px solid rgba(0,0,0,0.05);
    }
    .card:hover {
        transform: translateY(-8px);
        box-shadow: 0 16px 48px rgba(0,0,0,0.1);
        border: 2px solid #EC4899;
    }
    .card-icon {
        font-size: 60px;
        margin-bottom: 15px;
    }
    .card-title {
        font-size: 22px;
        font-weight: 800;
        color: #1E293B !important;
        margin-bottom: 10px;
    }
    .card-desc {
        font-size: 15px;
        color: #EC4899 !important;
        line-height: 1.6;
        margin-bottom: 20px;
    }
    
    /* FEATURE LIST */
    .feature-list-item {
        background: #FFFFFF !important;
        padding: 20px;
        border-radius: 16px;
        box-shadow: 0 4px 16px rgba(0,0,0,0.05);
        margin-bottom: 15px;
        border: 1px solid rgba(0,0,0,0.05);
    }
    .feature-list-item p {
        color: #EC4899 !important;
    }
    
    /* TECH STACK CARDS */
    .tech-card {
        background: #FFFFFF !important;
        padding: 25px;
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.05);
        text-align: center;
        height: 180px;
        transition: all 0.3s ease;
        border: 1px solid rgba(0,0,0,0.05);
    }
    .tech-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(0,0,0,0.1);
        border: 2px solid #EC4899;
    }
    .tech-icon {
        font-size: 45px;
        margin-bottom: 10px;
    }
    .tech-title {
        font-size: 18px;
        font-weight: 800;
        color: #1E293B !important;
        margin-bottom: 5px;
    }
    .tech-desc {
        font-size: 13px;
        color: #EC4899 !important;
    }
    
    /* EXPANDER */
    [data-testid="stExpander"] {
        background: #FFFFFF !important;
        border-radius: 16px;
        box-shadow: 0 4px 16px rgba(0,0,0,0.05);
        border: 1px solid rgba(0,0,0,0.05) !important;
        margin-bottom: 15px;
    }
    [data-testid="stExpander"] summary {
        font-weight: 700;
        font-size: 16px;
        color: #1E293B !important;
        padding: 10px;
    }
    [data-testid="stExpander"] div {
        color: #1E293B !important;
    }
    
    /* INPUT FIELDS */
    .stFileUploader, .stTextArea, .stSelectbox {
        background-color: #FFFFFF !important;
        border: 1px solid rgba(0,0,0,0.1) !important;
        color: #1E293B !important;
        border-radius: 12px;
    }
    .stTextArea textarea {
        background-color: #FFFFFF !important;
        color: #1E293B !important;
        border: 1px solid rgba(0,0,0,0.1) !important;
        border-radius: 12px;
    }
    .stTextArea textarea::placeholder {
        color: #EC4899 !important;
    }
    
    /* SUCCESS, WARNING, ERROR */
    .stAlert, .stSuccess {
        background: #EC4899 !important;
        color: #FFFFFF !important;
        border: 1px solid #EC4899 !important;
        border-radius: 12px;
    }
    .stWarning {
        background: #D97706 !important;
        color: #FFFFFF !important;
        border: 1px solid #D97706 !important;
        border-radius: 12px;
    }
    .stError {
        background: #DC2626 !important;
        color: #FFFFFF !important;
        border: 1px solid #DC2626 !important;
        border-radius: 12px;
    }
    </style>
""", unsafe_allow_html=True)

# History Session State
if "history" not in st.session_state:
    st.session_state.history = []

# =========================================================
# SIDEBAR NAVIGATION
# =========================================================
with st.sidebar:
    st.markdown('<div class="sidebar-title">💼 CareerMatch AI</div>', unsafe_allow_html=True)
    
    if st.button("🏠 Dashboard", use_container_width=True):
        st.session_state.page = "Dashboard"
    if st.button("🔍 CV Analyzer", use_container_width=True):
        st.session_state.page = "Analyzer"
    if st.button("📊 Analysis History", use_container_width=True):
        st.session_state.page = "History"

    st.markdown('<div class="sidebar-footer">Built with ❤️ using Streamlit & Groq</div>', unsafe_allow_html=True)

# Default Page
if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# =========================================================
# HELPER FUNCTIONS
# =========================================================
def extract_text_from_pdf(uploaded_file):
    try:
        reader = PdfReader(uploaded_file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text
    except Exception as e:
        st.error(f"Error reading PDF: {e}")
        return None


# =========================================================
# PAGE 1: DASHBOARD
# =========================================================
def page_dashboard():
    st.markdown("""
    <div class="hero-section">
        <h1 class="hero-title">💼 CareerMatch AI</h1>
        <p class="hero-subtitle">Your Intelligent Career Companion</p>
        <p style="font-size: 18px; color: #EC4899;">Analyze your CV against any job description instantly. Get detailed insights, ATS keywords, and interview prep questions.</p>
    </div>
    """, unsafe_allow_html=True)

    if len(st.session_state.history) > 0:
        st.markdown("<h3 style='text-align: center; color: #1E293B;'>📊 Your Performance</h3>", unsafe_allow_html=True)
        
        total_analyses = len(st.session_state.history)
        avg_score = sum(entry["score"] for entry in st.session_state.history) / total_analyses
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{total_analyses}</div>
                <div class="stat-label">Total Analyses</div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{avg_score:.1f}%</div>
                <div class="stat-label">Average Score</div>
            </div>
            """, unsafe_allow_html=True)
        with col3:
            strong_count = sum(1 for entry in st.session_state.history if entry["score"] >= 75)
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{strong_count}</div>
                <div class="stat-label">Strong Matches</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<h3 style='text-align: center; color: #1E293B; margin-top: 40px;'>🚀 How It Works</h3>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="card">
            <div class="card-icon">📄</div>
            <div class="card-title">Step 1: Upload CV</div>
            <div class="card-desc">Upload your Resume in PDF format. The AI will read your CV and extract your skills.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Upload Now", key="btn_step1"):
            st.session_state.page = "Analyzer"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="card">
            <div class="card-icon">🎯</div>
            <div class="card-title">Step 2: Paste Job</div>
            <div class="card-desc">Paste the exact Job Description you are targeting for your next role.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Paste Here", key="btn_step2"):
            st.session_state.page = "Analyzer"
            st.rerun()

    with col3:
        st.markdown("""
        <div class="card">
            <div class="card-icon">✨</div>
            <div class="card-title">Step 3: Get Insights</div>
            <div class="card-desc">Hit Analyze to get your match score, missing skills, and improvement tips!</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Analyze Now", key="btn_step3"):
            st.session_state.page = "Analyzer"
            st.rerun()

    st.markdown("<h3 style='text-align: center; color: #1E293B; margin-top: 40px;'>🌟 Key Features</h3>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="feature-list-item">
            <h4>📊 Real-time Match Score</h4>
            <p style="color: #EC4899;">Get an instant, accurate score between 0-100% showing how well your CV fits the job.</p>
        </div>
        <div class="feature-list-item">
            <h4>🎯 ATS Keywords</h4>
            <p style="color: #EC4899;">Discover the exact keywords and phrases the Applicant Tracking System is looking for.</p>
        </div>
        <div class="feature-list-item">
            <h4>🔍 Skill Gap Analysis</h4>
            <p style="color: #EC4899;">Find out which skills you are missing and which ones you already have.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-list-item">
            <h4>🛠️ Improvement Suggestions</h4>
            <p style="color: #EC4899;">Get actionable advice on how to improve your CV and make it stand out.</p>
        </div>
        <div class="feature-list-item">
            <h4>📝 Improved Bullet Points</h4>
            <p style="color: #EC4899;">Get AI-generated bullet point examples that you can directly copy to your CV.</p>
        </div>
        <div class="feature-list-item">
            <h4>🗣️ Interview Preparation</h4>
            <p style="color: #EC4899;">Get 5 relevant interview questions based on your CV and the job description.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<h3 style='text-align: center; color: #1E293B; margin-top: 40px;'>🛠️ Built With</h3>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
        <div class="tech-card">
            <div class="tech-icon">🐍</div>
            <div class="tech-title">Python</div>
            <div class="tech-desc">Core Language</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="tech-card">
            <div class="tech-icon">🚀</div>
            <div class="tech-title">Streamlit</div>
            <div class="tech-desc">Web Framework</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="tech-card">
            <div class="tech-icon">🤖</div>
            <div class="tech-title">Groq AI</div>
            <div class="tech-desc">LLM Engine</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
        <div class="tech-card">
            <div class="tech-icon">📊</div>
            <div class="tech-title">Plotly</div>
            <div class="tech-desc">Data Visualization</div>
        </div>
        """, unsafe_allow_html=True)


# =========================================================
# PAGE 2: CV ANALYZER
# =========================================================
def page_analyzer():
    st.title("🔍 CV Analyzer")

    tab1, tab2, tab3, tab4 = st.tabs(["📥 1. Inputs", "📊 2. Score & Decision", "🧩 3. Detailed Analysis", "🚀 4. Actionable Insights"])

    with tab1:
        st.header("📥 Step 1: Provide Inputs")
        col_upload, col_job = st.columns(2)
        
        with col_upload:
            uploaded_file = st.file_uploader("Upload your CV (PDF)", type=["pdf"])
            if uploaded_file:
                st.success(f"CV Uploaded: {uploaded_file.name}")
        
        with col_job:
            job_description = st.text_area("Paste the Job Description here", height=250)
        
        analyze_btn = st.button("🚀 Analyze Match", use_container_width=True)

    if analyze_btn:
        if uploaded_file is None:
            st.warning("Please upload a CV PDF file in Tab 1.")
        elif not job_description.strip():
            st.warning("Please paste a Job Description in Tab 1.")
        else:
            with st.spinner("AI is analyzing your CV..."):
                cv_text = extract_text_from_pdf(uploaded_file)
                if cv_text:
                    try:
                        result = analyze_cv(cv_text, job_description)
                        
                        st.session_state.history.append({
                            "filename": uploaded_file.name,
                            "job_description": job_description,
                            "score": result.match_score,
                            "decision": result.application_decision,
                            "data": result.model_dump()
                        })

                        with tab2:
                            st.header("📊 Step 2: Match Score & Decision")
                            st.success("Analysis Complete! 🎉")
                            col1, col2 = st.columns([1, 3])
                            with col1:
                                st.metric(label="Match Score", value=f"{result.match_score}%", delta="AI Analysis")
                            with col2:
                                st.markdown(f"### 📌 Decision: **{result.application_decision}**")
                                st.info(result.decision_reason)

                        with tab3:
                            st.header("🧩 Step 3: Detailed Skills & Gaps")
                            
                            with st.expander("✅ 1. Matching Skills & ATS Keywords", expanded=True):
                                col_skills, col_ats = st.columns(2)
                                with col_skills:
                                    st.markdown("**🔹 Matching Skills**")
                                    for skill in result.matching_skills:
                                        st.markdown(f"- {skill}")
                                with col_ats:
                                    st.markdown("**🎯 ATS Keywords**")
                                    for kw in result.ats_keywords:
                                        st.markdown(f"`{kw}`")

                            with st.expander("🔸 2. Missing Skills & Experience Gaps", expanded=True):
                                col_miss, col_gaps = st.columns(2)
                                with col_miss:
                                    st.markdown("**❌ Missing Skills**")
                                    for skill in result.missing_skills:
                                        st.markdown(f"- {skill}")
                                with col_gaps:
                                    st.markdown("**🕳️ Experience Gaps**")
                                    for gap in result.experience_gaps:
                                        st.markdown(f"- {gap}")

                            with st.expander("🟢 3. Candidate Strengths", expanded=True):
                                st.markdown("**💪 Strong Points:**")
                                st.markdown("""
                                <ul style="margin-left: 20px;">
                                """, unsafe_allow_html=True)
                                for s in result.strengths:
                                    st.markdown(f"<li>{s}</li>", unsafe_allow_html=True)
                                st.markdown("</ul>", unsafe_allow_html=True)

                            with st.expander("📉 4. Summary & Decision Reason", expanded=True):
                                st.write(result.decision_reason)

                        with tab4:
                            st.header("🚀 Step 4: Actionable Insights")
                            
                            with st.expander("🛠️ 1. Improvement Suggestions", expanded=True):
                                st.markdown("**Add these skills and experience to strengthen your profile:**")
                                for i, suggestion in enumerate(result.improvement_suggestions, 1):
                                    st.markdown(f"{i}. {suggestion}")

                            with st.expander("📝 2. Improved CV Bullet Example", expanded=True):
                                st.markdown("**Add this type of bullet point to your CV:**")
                                st.code(result.improved_bullet_example, language="markdown")

                            with st.expander("🗣️ 3. Interview Questions", expanded=True):
                                st.markdown("**Be prepared to answer these questions:**")
                                for i, q in enumerate(result.interview_questions, 1):
                                    st.markdown(f"**Q{i}:** {q}")

                    except ValueError as e:
                        st.error(f"Analysis Error: {e}")
                    except Exception as e:
                        st.error(f"An unexpected error occurred: {e}")
    
    elif len(st.session_state.history) > 0:
        st.info("Tip: Results are shown in the next tabs. Please click on them to view detailed insights.")


# =========================================================
# PAGE 3: HISTORY
# =========================================================
def page_history():
    st.title("📊 Analysis History")

    if len(st.session_state.history) == 0:
        st.info("No analysis history found. Go to the CV Analyzer page to run your first analysis!")
    else:
        history = st.session_state.history
        
        tab1, tab2, tab3 = st.tabs(["📋 1. All Records", "🔍 2. Job Details", "📊 3. Result Analysis"])

        with tab1:
            data = []
            for idx, entry in enumerate(history):
                data.append({
                    "ID": idx + 1,
                    "CV Filename": entry["filename"],
                    "Match Score": f'{entry["score"]}%',
                    "Decision": entry["decision"]
                })
            
            df = pd.DataFrame(data)
            st.dataframe(df, use_container_width=True)

        with tab2:
            st.subheader("🔍 Job Details")
            options = {f'#{idx+1} - {entry["filename"]} ({entry["score"]}%)': idx for idx, entry in enumerate(history)}
            selected = st.selectbox("Select a record to view the Job Description used:", options.keys())
            
            if selected:
                idx = options[selected]
                entry = history[idx]
                job_desc = entry.get("job_description", "Not Available")

                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"**📄 CV File:** {entry['filename']}")
                    st.markdown(f"**📊 Score:** {entry['score']}%")
                    st.markdown(f"**📌 Decision:** {entry['decision']}")
                
                with col2:
                    st.markdown("**📝 Job Description Used:**")
                    with st.expander("View Full Job Description"):
                        st.write(job_desc)

        with tab3:
            st.subheader("📊 Result Analysis")
            if 'selected' not in locals():
                selected = 0
            
            idx = options[selected] if selected in options else 0
            entry = history[idx]
            result_data = entry["data"]

            with st.container():
                st.markdown("""
                <div class="detail-section">
                    <div class="detail-section-title" style="color: #1E293B;">🎯 1. Match Score Overview</div>
                """, unsafe_allow_html=True)
                
                score = result_data["match_score"]
                decision = result_data["application_decision"]
                reason = result_data["decision_reason"]
                
                fig_gauge = go.Figure(go.Indicator(
                    mode = "gauge+number",
                    value = score,
                    domain = {'x': [0, 1], 'y': [0, 1]},
                    title = {'text': "Match Score (%)", 'font': {'size': 24}},
                    gauge = {
                        'axis': {'range': [None, 100]},
                        'bar': {'color': "#EC4899"},
                        'steps': [
                            {'range': [0, 50], 'color': "lightcoral"},
                            {'range': [50, 75], 'color': "orange"},
                            {'range': [75, 100], 'color': "lightgreen"}
                        ],
                        'threshold': {
                            'line': {'color': "red", 'width': 4},
                            'thickness': 0.75,
                            'value': 90
                        }
                    }
                ))
                fig_gauge.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
                st.plotly_chart(fig_gauge, use_container_width=True)
                
                st.markdown(f"""
                **📌 Decision:** {decision}
                
                **💡 Reason:** {reason}
                """)
                st.markdown("</div>", unsafe_allow_html=True)

            with st.container():
                st.markdown("""
                <div class="detail-section">
                    <div class="detail-section-title" style="color: #1E293B;">📊 2. Skills Comparison</div>
                """, unsafe_allow_html=True)
                
                match_count = len(result_data["matching_skills"])
                missing_count = len(result_data["missing_skills"])
                strength_count = len(result_data["strengths"])
                
                counts = {
                    'Category': ['Matching Skills', 'Missing Skills', 'Strengths'],
                    'Count': [match_count, missing_count, strength_count]
                }
                df_counts = pd.DataFrame(counts)
                
                fig_bar = px.bar(
                    df_counts, 
                    x='Category', 
                    y='Count', 
                    title="Skills & Strengths Comparison",
                    color='Category',
                    color_discrete_map={
                        'Matching Skills': '#EC4899',
                        'Missing Skills': '#DC2626',
                        'Strengths': '#F472B6'
                    },
                    text='Count'
                )
                fig_bar.update_layout(showlegend=False, height=400, margin=dict(l=20, r=20, t=50, b=20))
                st.plotly_chart(fig_bar, use_container_width=True)
                
                st.markdown(f"""
                **🔍 Summary:**
                - You have **{match_count}** matching skills.
                - You are missing **{missing_count}** required skills.
                - You have **{strength_count}** key strengths.
                """)
                st.markdown("</div>", unsafe_allow_html=True)

            with st.container():
                st.markdown("""
                <div class="detail-section">
                    <div class="detail-section-title" style="color: #1E293B;">🕸️ 3. Skills Profile (Radar Chart)</div>
                """, unsafe_allow_html=True)
                
                all_skills = list(set(result_data["matching_skills"] + result_data["missing_skills"] + result_data["strengths"]))
                all_skills = all_skills[:8]
                
                matching_set = set(result_data["matching_skills"])
                missing_set = set(result_data["missing_skills"])
                
                values = []
                for skill in all_skills:
                    if skill in matching_set:
                        values.append(100)
                    elif skill in missing_set:
                        values.append(20)
                    else:
                        values.append(70)
                
                fig_radar = go.Figure(data=go.Scatterpolar(
                    r=values,
                    theta=all_skills,
                    fill='toself',
                    fillcolor='rgba(236, 72, 153, 0.2)',
                    line=dict(color='#EC4899', width=2)
                ))
                fig_radar.update_layout(
                    polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                    showlegend=False,
                    height=500,
                    margin=dict(l=40, r=40, t=50, b=40)
                )
                st.plotly_chart(fig_radar, use_container_width=True)
                
                st.markdown(f"""
                **🧠 Interpretation:**
                The radar chart shows your overall skill profile. 
                - **High points (Light Pink):** These are your strong and matching skills.
                - **Low points (Red):** These are the missing skills you need to focus on.
                """)
                st.markdown("</div>", unsafe_allow_html=True)

            with st.container():
                st.markdown("""
                <div class="detail-section">
                    <div class="detail-section-title" style="color: #1E293B;">📋 4. Detailed Breakdown</div>
                """, unsafe_allow_html=True)
                
                col3, col4 = st.columns(2)
                with col3:
                    st.subheader("✅ Matching Skills")
                    for skill in result_data["matching_skills"]:
                        st.write(f"- {skill}")
                    
                    st.subheader("❌ Missing Skills")
                    for skill in result_data["missing_skills"]:
                        st.write(f"- {skill}")
                
                with col4:
                    st.subheader("⭐ Strengths")
                    for s in result_data["strengths"]:
                        st.write(f"- {s}")
                    
                    st.subheader("🛠️ Suggestions")
                    for suggestion in result_data["improvement_suggestions"]:
                        st.write(f"- {suggestion}")
                
                st.divider()
                st.write(f"**Decision Reason:** {result_data['decision_reason']}")
                st.markdown("</div>", unsafe_allow_html=True)


# =========================================================
# ROUTING
# =========================================================
if st.session_state.page == "Dashboard":
    page_dashboard()
elif st.session_state.page == "Analyzer":
    page_analyzer()
elif st.session_state.page == "History":
    page_history()