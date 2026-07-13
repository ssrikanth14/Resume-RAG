def compare_skills(resume_skills, jd_skills):
    """
    Compare resume skills with job description skills.
    """

    resume_set = set(skill.lower() for skill in resume_skills)
    jd_set = set(skill.lower() for skill in jd_skills)

    matched = sorted(resume_set & jd_set)
    missing = sorted(jd_set - resume_set)

    if len(jd_set) == 0:
        score = 0
    else:
        score = round((len(matched) / len(jd_set)) * 100)

    return {
        "score": score,
        "matched": matched,
        "missing": missing
    }