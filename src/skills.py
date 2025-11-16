# skills.py

import re

# Common skills list (you can expand later)
COMMON_SKILLS = [
    "python", "java", "c", "c++", "javascript",
    "sql", "mysql", "mongodb", "html", "css",
    "machine learning", "data analysis", "deep learning",
    "communication", "teamwork", "leadership",
    "excel", "power bi", "tableau",
    "react", "node", "django", "flask",
    "problem solving", "critical thinking"
]

def extract_skills(text):
    text = text.lower()
    found = []

    for skill in COMMON_SKILLS:
        # Check if skill is present in the text
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, text):
            found.append(skill)

    return list(set(found))


def compare_skills(resume_text, job_text):
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    missing = [s for s in job_skills if s not in resume_skills]

    return resume_skills, job_skills, missing
