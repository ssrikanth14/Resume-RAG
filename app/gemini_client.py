import google.generativeai as genai

from app.config import Config

# Configure Gemini
genai.configure(api_key=Config.GEMINI_API_KEY)

# Load model
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_response(prompt):
    """
    Send a prompt to Gemini and return the response.
    """

    response = model.generate_content(prompt)

    return response.text