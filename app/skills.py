TECH_SKILLS = [
    "Python",
    "C++",
    "Java",
    "C",
    "JavaScript",
    "TypeScript",

    "React",
    "Angular",
    "Vue",

    "Node.js",
    "Express",

    "MongoDB",
    "MySQL",
    "PostgreSQL",

    "TensorFlow",
    "PyTorch",
    "Scikit-learn",

    "Docker",
    "Kubernetes",

    "AWS",
    "Azure",
    "GCP",

    "Git",
    "GitHub",

    "Machine Learning",
    "Deep Learning",

    "NLP",
    "LLM",

    "LangChain",
    "FAISS",

    "Streamlit",
    "FastAPI"
]

import re


def extract_skills(text):
    """
    Extract known technical skills from text.
    """

    found = set()

    text_lower = text.lower()

    for skill in TECH_SKILLS:

        if re.search(r"\b" + re.escape(skill.lower()) + r"\b", text_lower):

            found.add(skill)

    return sorted(found)
