def generate_suggestions(
    resume_skills,
    required_skills
):

    missing = []

    for skill in required_skills:

        if skill not in resume_skills:

            missing.append(skill)

    suggestions = []

    for skill in missing:

        suggestions.append(
            f"Learn {skill}"
        )

    return missing, suggestions