

from app.gemini_client import generate_response


def generate_ats_report(
    score,
    matched_skills,
    missing_skills
):
    """
    Generate an ATS analysis report.
    """

    prompt = f"""
You are an experienced technical recruiter.

A candidate has already been evaluated.

ATS Score:
{score}%

Matched Skills:
{matched_skills}

Missing Skills:
{missing_skills}

Generate a report with the following sections:

1. Overall Evaluation
2. Candidate Strengths
3. Areas for Improvement
4. Suggestions to Improve the Resume
5. Recommended Next Learning Steps

Keep the report concise, professional, and practical.
"""

    return generate_response(prompt)