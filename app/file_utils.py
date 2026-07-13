import tempfile

from app.parser import extract_text


def extract_resume_text(uploaded_file):
    """
    Save an uploaded PDF temporarily and return its extracted text.
    """

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp:

        temp.write(uploaded_file.read())

        pdf_path = temp.name

    return extract_text(pdf_path)