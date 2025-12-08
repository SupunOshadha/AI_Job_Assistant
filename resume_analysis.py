import spacy
import json

nlp = spacy.load("en_core_web_sm")

with open("skill_dictionary.json") as f:
    skill_dict = json.load(f)


def extract_text(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def analyze_resume(resume_text, job_title=None):
    result = "=== Resume Analysis ===\n"
    sections = ["Education", "Experience", "Skills", "Projects"]
    missing_sections = [s for s in sections if s.lower() not in resume_text.lower()]
    result += f"Missing Sections: {missing_sections if missing_sections else 'None'}\n"

    if job_title and job_title in skill_dict:
        resume_doc = nlp(resume_text)
        words = [token.text for token in resume_doc if token.is_alpha]
        missing_skills = [skill for skill in skill_dict[job_title] if skill.lower() not in [w.lower() for w in words]]
        result += f"Missing Skills for {job_title}: {missing_skills if missing_skills else 'None'}\n"
    return result
