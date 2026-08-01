import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in __import__('sys').path:
    __import__('sys').path.insert(0, str(ROOT))

spec = importlib.util.spec_from_file_location("app", ROOT / "app.py")
app_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app_module)


def test_extract_skills_finds_common_terms():
    text = "Experienced Python developer with Flask and PostgreSQL experience."
    skills = app_module.extract_skills(text)
    assert "python" in skills
    assert "flask" in skills
    assert "postgresql" in skills


def test_analyze_resume_returns_match_score_and_missing_skills():
    resume_text = "I have strong Python, Flask, and SQL experience."
    job_description = "We need a Python developer with Flask and AWS experience."

    result = app_module.analyze_resume(resume_text, job_description)

    assert result["score"] >= 50
    assert "python" in result["matched_skills"]
    assert "flask" in result["matched_skills"]
    assert "aws" in result["missing_skills"]
