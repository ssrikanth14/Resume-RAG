from app.llm.gemini_client import generate_response


def ats_analysis(resume_text, job_description):

    prompt = f"""
You are an expert ATS Resume Analyzer.

Compare the following resume with the job description.

Return:

1. ATS Match Score (0-100)

2. Matching Skills

3. Missing Skills

4. Resume Strengths

5. Resume Weaknesses

6. Suggestions to improve the resume.

Resume:

{resume_text}

Job Description:

{job_description}
"""

    return generate_response(prompt)