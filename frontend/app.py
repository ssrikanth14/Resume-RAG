import streamlit as st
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