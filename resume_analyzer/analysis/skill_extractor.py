SKILLS = [

    "python",
    "django",
    "sql",
    "mysql",
    "sql server",
    "javascript",
    "html",
    "css",
    "react",
    "laravel"
]
def extract_skills(text):

    found = []
    text = text.lower()

    for skill in SKILLS:
        if skill.lower() in text:
            found.append(skill.lower())

    return found