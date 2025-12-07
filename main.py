import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from suitability_score import calculate_suitability
import spacy
import json
import os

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


def recommend_questions(missing_skills):
    result = "\n=== Suggested Practice Questions ===\n"
    for skill in missing_skills:
        result += f"- Explain concepts or solve problems using {skill}\n"
    return result


# GUI Functions
def browse_resume():
    path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
    if path:
        resume_path_var.set(path)


def browse_job():
    path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
    if path:
        job_path_var.set(path)


def run_analysis():
    resume_file = resume_path_var.get()
    job_file = job_path_var.get()

    if not resume_file or not os.path.exists(resume_file):
        messagebox.showerror("Error", "Resume file not found!")
        return

    resume_text = extract_text(resume_file)
    output_text.delete(1.0, tk.END)
    result = ""

    job_title = None
    if job_file:
        if os.path.exists(job_file):
            jd_text = extract_text(job_file)
            jd_result, job_skills_found = extract_job_skills(jd_text)
            result += jd_result
            if job_skills_found:
                # Choose job with most matched skills
                job_title = max(job_skills_found, key=lambda k: len(job_skills_found[k]))
                result += f"\nMost suitable job based on description: {job_title}\n"
            else:
                result += "No skills matched any job category.\n"
        else:
            messagebox.showwarning("Warning", "Job description file not found!")

    result += analyze_resume(resume_text, job_title)

    # Suitability Score + Recommendations
    if job_title and job_title in skill_dict:
        resume_doc = nlp(resume_text)
        resume_words = [token.text.lower() for token in resume_doc if token.is_alpha]

        required_skills = [skill.lower() for skill in skill_dict[job_title]]
        existing_skills = [skill for skill in required_skills if skill in resume_words]
        missing_skills = [skill for skill in required_skills if skill not in resume_words]

        # Calculate suitability score
        score = calculate_suitability(existing_skills, required_skills)

        result += "\n=== Suitability Score ===\n"
        result += f"Your profile matches the job by: {score}%\n"

        if score >= 80:
            result += "✅ You are highly suitable for this job.\n"
        elif score >= 60:
            result += "⚠ You are moderately suitable. Improve missing skills.\n"
        else:
            result += "❌ You need significant improvement for this role.\n"

        # Recommend interview questions
        if missing_skills:
            result += recommend_questions(missing_skills)

    output_text.insert(tk.END, result)



# GUI Layout
root = tk.Tk()
root.title("AI Job Application Assistant")
root.geometry("700x600")

resume_path_var = tk.StringVar()
job_path_var = tk.StringVar()

tk.Label(root, text="Select Resume File:").pack(pady=5)
tk.Entry(root, textvariable=resume_path_var, width=80).pack()
tk.Button(root, text="Browse", command=browse_resume).pack(pady=5)

tk.Label(root, text="Select Job Description File (Optional):").pack(pady=5)
tk.Entry(root, textvariable=job_path_var, width=80).pack()
tk.Button(root, text="Browse", command=browse_job).pack(pady=5)

tk.Button(root, text="Run Analysis", command=run_analysis, bg="green", fg="white").pack(pady=10)

output_text = scrolledtext.ScrolledText(root, width=80, height=25)
output_text.pack(pady=10)

root.mainloop()
