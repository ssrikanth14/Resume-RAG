import pdfplumber


def extract_text(pdf_path):
    """
    Extract text from all pages of a PDF.
    """

    all_text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()

            if text:
                all_text += text + "\n"

    return all_text