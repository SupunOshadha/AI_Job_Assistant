# AI Job Application Assistant

An intelligent system to enhance student job readiness by analyzing resumes, comparing them with job descriptions, and providing meaningful feedback.

---

## 📌 Project Overview
Final-year undergraduate students often struggle to tailor resumes for specific job roles. This project implements an **AI Job Application Assistant** that:
- Analyzes resumes for missing sections and skills
- Extracts key requirements from job descriptions using NLP
- Classifies job roles based on skill dictionaries
- Calculates a suitability score
- Recommends improvements and practice interview questions

This system helps students improve their job applications and prepare more effectively for interviews.

---

## 🛠️ Technologies Used
- **Python 3**
- **SpaCy** (`en_core_web_sm` model) for Natural Language Processing
- **Tkinter** for GUI
- **JSON/Text files** for datasets
- **PyCharm IDE** (development environment)

---

## 📂 Project Structure
AI_Job_Assistant/
│── main.py # GUI entry point
│── resume_analysis.py # Resume analysis functions 
│── job_analysis.py # Job description analysis functions 
│── recommendations.py # Interview question recommendations 
│── suitability_score.py # Suitability score calculation 
│── skill_dictionary.json # Skills database (20 job roles) 
│── resumes/ # Sample resumes (10 files) 
│── job_descriptions/ # Sample job descriptions (10 files)


---

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/SupunOshadha/AI_Job_Assistant.git
   cd AI_Job_Assistant
   
pip install spacy
python -m spacy download en_core_web_sm

python main.py

