
import streamlit as st
import PyPDF2
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background-color: #0e1117;
    color: white;
}

h1 {
    color: #8b5cf6;
}

div[data-testid="stMetric"] {
    background-color: #1c2333;
    padding: 20px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SKILLS DATABASE ----------------

SKILLS = [
    "python", "java", "c++", "sql",
    "machine learning", "deep learning",
    "artificial intelligence", "nlp",
    "data analysis", "data science",
    "pandas", "numpy", "matplotlib",
    "power bi", "tableau", "excel",
    "html", "css", "javascript",
    "react", "flask", "django",
    "streamlit", "tensorflow", "pytorch",
    "scikit-learn", "git", "github",
    "mysql", "mongodb", "aws",
    "azure", "docker", "kubernetes",
    "communication", "leadership",
    "problem solving", "teamwork"
]

# ---------------- PDF TEXT EXTRACTION ----------------

def extract_text_from_pdf(pdf_file):

    text = ""

    reader = PyPDF2.PdfReader(pdf_file)

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


# ---------------- SKILL EXTRACTION ----------------

def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):

            found_skills.append(skill)

    return found_skills


# ---------------- RESUME SCORE ----------------

def calculate_resume_score(resume_text):

    sections = [
        "education",
        "experience",
        "skills",
        "projects"
    ]

    score = 0

    for section in sections:

        if section in resume_text.lower():

            score += 25

    return score


# ---------------- JOB MATCHING ----------------

def calculate_match(resume_text, job_description):

    documents = [
        resume_text,
        job_description
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    tfidf_matrix = vectorizer.fit_transform(
        documents
    )

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return round(similarity * 100, 2)


# ---------------- HEADER ----------------

st.title("🤖 AI Resume Analyzer")

st.subheader(
    "Smart Resume Screening & Job Matching System"
)

st.write(
    "Upload your resume and analyze your skills, "
    "resume quality and job compatibility using NLP."
)

st.divider()

# ---------------- SIDEBAR ----------------

st.sidebar.title("About Project")

st.sidebar.info(
    """
    AI Resume Analyzer

    Features:
    - Resume Parsing
    - NLP Analysis
    - Skill Extraction
    - ATS-style Score
    - Job Matching
    - Missing Skills Detection
    """
)

# ---------------- INPUTS ----------------

col1, col2 = st.columns(2)

with col1:

    uploaded_file = st.file_uploader(
        "Upload Your Resume (PDF)",
        type=["pdf"]
    )

with col2:

    job_description = st.text_area(
        "Paste Job Description",
        height=180,
        placeholder="Paste the job description here..."
    )

# ---------------- ANALYSIS ----------------

if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:

        st.error("Please upload your resume PDF.")

    elif not job_description.strip():

        st.error("Please enter a job description.")

    else:

        with st.spinner("Analyzing your resume..."):

            try:

                resume_text = extract_text_from_pdf(
                    uploaded_file
                )

                if not resume_text.strip():

                    st.error(
                        "No text found. Please upload a "
                        "text-based PDF resume."
                    )

                    st.stop()

                resume_skills = extract_skills(
                    resume_text
                )

                job_skills = extract_skills(
                    job_description
                )

                matched_skills = [
                    skill for skill in job_skills
                    if skill in resume_skills
                ]

                missing_skills = [
                    skill for skill in job_skills
                    if skill not in resume_skills
                ]

                match_score = calculate_match(
                    resume_text,
                    job_description
                )

                resume_score = calculate_resume_score(
                    resume_text
                )

            except Exception as e:

                st.error(f"Analysis failed: {e}")

                st.stop()

        # ---------------- RESULTS ----------------

        st.success("Resume Analysis Completed!")

        st.divider()

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Job Match Score",
            f"{match_score}%"
        )

        c2.metric(
            "Resume Quality Score",
            f"{resume_score}/100"
        )

        c3.metric(
            "Matched Skills",
            f"{len(matched_skills)}/{len(job_skills)}"
        )

        st.divider()

        # ---------------- TABS ----------------

        tab1, tab2, tab3, tab4 = st.tabs([
            "📊 Overview",
            "✅ Matched Skills",
            "❌ Missing Skills",
            "💡 Suggestions"
        ])

        with tab1:

            st.subheader("Resume Overview")

            st.write(
                f"Extracted Resume Characters: "
                f"{len(resume_text)}"
            )

            st.write(
                f"Skills Found: {len(resume_skills)}"
            )

            st.write(
                f"Skills Required: {len(job_skills)}"
            )

            st.write(
                f"Skills Matched: {len(matched_skills)}"
            )

            st.progress(
                match_score / 100
            )

            st.caption(
                "Job match score is based on TF-IDF "
                "text similarity, not a hiring probability."
            )

        with tab2:

            st.subheader("Matched Skills")

            if matched_skills:

                for skill in matched_skills:

                    st.success(skill.title())

            else:

                st.warning(
                    "No matching skills found."
                )

        with tab3:

            st.subheader("Missing Skills")

            if missing_skills:

                for skill in missing_skills:

                    st.error(skill.title())

            else:

                st.success(
                    "All detected job skills are present!"
                )

        with tab4:

            st.subheader("Resume Improvement Suggestions")

            if resume_score < 100:

                st.warning(
                    "Add clearly labeled Education, "
                    "Experience, Skills and Projects sections "
                    "where applicable."
                )

            if missing_skills:

                st.write(
                    "Consider learning and adding these "
                    "relevant skills if you genuinely have them:"
                )

                for skill in missing_skills:

                    st.write(f"- {skill.title()}")

            if match_score < 50:

                st.warning(
                    "Your resume has low text similarity "
                    "with this job description. Consider "
                    "tailoring your resume to the role."
                )

            else:

                st.info(
                    "Review your resume for relevant "
                    "skills, projects and experience."
                )

        # ---------------- DOWNLOAD REPORT ----------------

        report = f"""
AI RESUME ANALYZER REPORT

Job Match Score: {match_score}%

Resume Quality Score: {resume_score}/100

Matched Skills:
{', '.join(matched_skills)}

Missing Skills:
{', '.join(missing_skills)}

Extracted Resume Skills:
{', '.join(resume_skills)}
"""

        st.download_button(
            label="Download Analysis Report",
            data=report,
            file_name="resume_analysis.txt",
            mime="text/plain"
        )

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "AI Resume Analyzer | Python | NLP | "
    "Scikit-learn | Streamlit"
)
