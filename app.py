def analyze_skills(user_skills):
    required_skills = ["python", "data structures", "sql", "machine learning"]
    score = 0
    missing_skills = []

    for skill in required_skills:
        if skill in user_skills:
            score += 25
        else:
            missing_skills.append(skill)

    return score, missing_skills


if __name__ == "__main__":
    skills = ["python", "sql"]
    score, missing = analyze_skills(skills)

    print("Career Readiness Score:", score)
    print("Skills to improve:", missing)
