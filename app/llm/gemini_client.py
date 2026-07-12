import os

import google.generativeai as genai
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Read API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Configure Gemini
genai.configure(api_key=api_key)

# Load model
model = genai.GenerativeModel("gemini-2.5-flash")

def generate_response(prompt):
    """
    Send a prompt to Gemini and return the response.
    """

    response = model.generate_content(prompt)

    return response.text