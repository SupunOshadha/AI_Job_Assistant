def calculate_suitability(resume_skills, job_skills):
    if len(job_skills) == 0:
        return 0

    matched = len(set(resume_skills).intersection(set(job_skills)))
    total = len(job_skills)

    score = (matched / total) * 100
    return round(score, 2)
