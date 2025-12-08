import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import os
import spacy

import json
from resume_analysis import extract_text, analyze_resume
from job_analysis import extract_job_skills
from recommendations import recommend_questions
from suitability_score import calculate_suitability

nlp = spacy.load("en_core_web_sm")

with open("skill_dictionary.json") as f:
    skill_dict = json.load(f)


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
