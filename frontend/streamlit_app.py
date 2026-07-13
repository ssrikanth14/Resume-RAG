import os
import sys

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

if project_root not in sys.path:
    sys.path.append(project_root)

import streamlit as st
from app.pipeline import process_resume
from app.skills import extract_skills
from app.matcher import compare_skills
from app.ats import generate_ats_report
from app.interview import generate_interview_questions
from app.file_utils import extract_resume_text


st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="wide"
)

# ----------------------------------------------------
# Header
# ----------------------------------------------------

st.title("🤖 AI Resume Analyzer & Interview Assistant")

st.caption(
    "AI Powered Resume Chat • ATS Analysis • Interview Preparation"
)

st.divider()

# ----------------------------------------------------
# Sidebar
# ----------------------------------------------------

st.sidebar.title("Navigation")

feature = st.sidebar.radio(
    "Choose Feature",
    [
        "📄 Resume Chat",
        "📊 ATS Analysis",
        "🎤 Interview Questions"
    ]
)

# ----------------------------------------------------
# Upload Section
# ----------------------------------------------------

col1, col2 = st.columns([2, 1])

with col1:

    uploaded_file = st.file_uploader(
        "📄 Upload Resume",
        type=["pdf"]
    )

with col2:

    st.info(
        """
**Supported**

- ✅ PDF Resume
- 📄 One file
- 📦 Maximum Size: 200 MB
"""
    )

# ----------------------------------------------------
# Inputs
# ----------------------------------------------------

job_description = ""
question = ""

if feature == "📊 ATS Analysis":

    job_description = st.text_area(
        "Paste Job Description",
        height=220
    )

elif feature == "📄 Resume Chat":

    question = st.text_input(
        "Ask a question about the resume"
    )

st.divider()

# ----------------------------------------------------
# Run Button
# ----------------------------------------------------

run = st.button(
    "🚀 Run Analysis",
    use_container_width=True,
    disabled=uploaded_file is None
)

if run:

    if uploaded_file is None:
        st.warning("Please upload a resume.")
        st.stop()

    # ====================================================
    # Resume Chat
    # ====================================================

    if feature == "📄 Resume Chat":

        if question.strip() == "":
            st.warning("Please enter a question.")
            st.stop()

        with st.spinner("Analyzing Resume..."):

            answer = process_resume(
                uploaded_file,
                question
            )

        st.success("Analysis Complete!")

        st.subheader("Result")

        st.markdown(answer)

    # ====================================================
    # ATS Analysis
    # ====================================================

    elif feature == "📊 ATS Analysis":

        if job_description.strip() == "":
            st.warning("Please paste the Job Description.")
            st.stop()

        with st.spinner("Analyzing Resume..."):

            resume_text = extract_resume_text(uploaded_file)

            resume_skills = extract_skills(resume_text)

            jd_skills = extract_skills(job_description)

            result = compare_skills(
                resume_skills,
                jd_skills
            )

            report = generate_ats_report(
                result["score"],
                result["matched"],
                result["missing"]
            )

        st.success("ATS Analysis Complete!")

        st.subheader("Result")

        col1, col2, col3 = st.columns(3)

        with col2:

            st.metric(
                "ATS Score",
                f'{result["score"]}%'
            )

        st.success("Matched Skills")

        if result["matched"]:

            for skill in result["matched"]:
                st.write(f"✅ {skill}")

        else:

            st.write("No matching skills found.")

        st.error("Missing Skills")

        if result["missing"]:

            for skill in result["missing"]:
                st.write(f"❌ {skill}")

        else:

            st.write("No missing skills.")

        st.subheader("🤖 AI Analysis")

        st.markdown(report)

    # ====================================================
    # Interview Questions
    # ====================================================

    elif feature == "🎤 Interview Questions":

        with st.spinner("Generating Interview Questions..."):

            resume_text = extract_resume_text(uploaded_file)

            questions = generate_interview_questions(
                resume_text
            )

        st.success("Interview Questions Generated!")

        with st.expander(
            "🎤 Generated Interview Questions",
            expanded=True
        ):

            st.markdown(questions)

# ----------------------------------------------------
# Footer
# ----------------------------------------------------

st.divider()

st.caption(
    "Developed using Streamlit • Gemini • LangChain • FAISS • Sentence Transformers"
)