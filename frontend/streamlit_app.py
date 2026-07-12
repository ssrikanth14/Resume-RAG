import streamlit as st
import os
import sys

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

if project_root not in sys.path:
    sys.path.append(project_root)

from app.pipeline import process_resume
st.set_page_config(
    page_title="Resume RAG",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")

st.write(
    "Upload your resume and ask questions using AI."
)
uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)
job_description = st.text_area(
    "Paste Job Description",
    height=250,
    placeholder="Paste the job description here..."
)
question = st.text_input(
    "Ask a question about the resume"
)
if st.button("Get Answer"):

    if uploaded_file is None:
        st.warning("Please upload a PDF.")

    elif question.strip() == "":
        st.warning("Please enter a question.")

    else:

        with st.spinner("Analyzing Resume..."):

            answer = process_resume(
                uploaded_file,
                question
            )

        st.success("Analysis Complete!")

        st.write(answer)