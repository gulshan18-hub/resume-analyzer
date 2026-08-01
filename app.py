import re
from typing import List, Dict

COMMON_SKILLS = {
    "python",
    "java",
    "javascript",
    "typescript",
    "react",
    "node",
    "flask",
    "django",
    "fastapi",
    "sql",
    "postgresql",
    "mysql",
    "mongodb",
    "aws",
    "docker",
    "kubernetes",
    "git",
    "linux",
    "machine learning",
    "ai",
    "data analysis",
    "excel",
    "tableau",
    "power bi",
    "testing",
    "pytest",
    "selenium",
    "azure",
    "c++",
    "c#",
    "html",
    "css",
}


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip().lower()


def extract_skills(text: str) -> List[str]:
    normalized = normalize_text(text)
    found = []
    for skill in sorted(COMMON_SKILLS, key=len, reverse=True):
        if re.search(rf"\b{re.escape(skill)}\b", normalized):
            found.append(skill)
    return found


def analyze_resume(resume_text: str, job_description: str) -> Dict[str, object]:
    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))

    matched_skills = sorted(resume_skills & job_skills)
    missing_skills = sorted(job_skills - resume_skills)

    score = round((len(matched_skills) / max(len(job_skills), 1)) * 100)
    if score < 0:
        score = 0
    if score > 100:
        score = 100

    return {
        "score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "summary": "Resume aligns with the job description based on detected skills.",
    }
