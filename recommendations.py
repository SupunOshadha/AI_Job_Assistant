def recommend_questions(missing_skills):
    result = "\n=== Suggested Practice Questions ===\n"
    for skill in missing_skills:
        result += f"- Explain concepts or solve problems using {skill}\n"
    return result
