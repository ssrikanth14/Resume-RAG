from app.gemini_client import generate_response


def generate_interview_questions(resume_text):
    """
    Generate interview questions from the resume.
    """

    prompt = f"""
You are a Senior Technical Interviewer.

Analyze the following resume and generate interview questions.

Return the questions in the following format.

### Technical Questions
- 5 questions

### Project-Based Questions
- 5 questions

### AI / Machine Learning Questions
- 5 questions (if applicable)

### Backend Questions
- 5 questions (if applicable)

### HR Questions
- 5 questions

Resume:

{resume_text}

Keep the questions realistic and similar to interviews at top tech companies.
"""

    return generate_response(prompt)