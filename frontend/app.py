import streamlit as st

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
    st.write("Generating answer...")