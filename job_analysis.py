import spacy
import json

nlp = spacy.load("en_core_web_sm")

with open("skill_dictionary.json") as f:
    skill_dict = json.load(f)


def extract_job_skills(jd_text):
    result = "=== Job Description Analysis ===\nKey Requirements:\n"
    jd_words = [token.text.lower() for token in nlp(jd_text) if token.is_alpha]
    job_skills_found = {}
    for job, skills in skill_dict.items():
        matched = [skill for skill in skills if skill.lower() in jd_words]
        if matched:
            job_skills_found[job] = matched
    for job, skills in job_skills_found.items():
        result += f"{job}: {skills}\n"
    return result, job_skills_found
