from fastapi import FastAPI, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pathlib import Path
from pypdf import PdfReader
from docx import Document
import os

from app import analyze_resume

app = FastAPI(title="Resume Analyzer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

HTML_PAGE = """
<!doctype html>
<html lang='en'>
<head>
  <meta charset='utf-8'>
  <meta name='viewport' content='width=device-width, initial-scale=1'>
  <title>Resume Analyzer</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 2rem; background: #f7f9fc; color: #1f2937; }
    .card { max-width: 900px; margin: auto; background: white; padding: 2rem; border-radius: 12px; box-shadow: 0 8px 24px rgba(0,0,0,0.08); }
    input, textarea, button { width: 100%; padding: 0.8rem; margin-top: 0.7rem; border-radius: 8px; border: 1px solid #d1d5db; }
    button { background: #2563eb; color: white; border: none; cursor: pointer; }
    .result { margin-top: 1.5rem; padding: 1rem; border-radius: 8px; background: #eff6ff; }
  </style>
</head>
<body>
  <div class='card'>
    <h1>Resume Analyzer</h1>
    <p>Upload a resume and compare it against a job description.</p>
    <form id='upload-form'>
      <input type='file' name='resume' accept='.pdf,.docx' required>
      <textarea name='job_description' rows='8' placeholder='Paste the job description here...'></textarea>
      <button type='submit'>Analyze Resume</button>
    </form>
    <div id='result' class='result' style='display:none;'></div>
  </div>
  <script>
    const form = document.getElementById('upload-form');
    const result = document.getElementById('result');
    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      const formData = new FormData(form);
      const response = await fetch('/analyze', { method: 'POST', body: formData });
      const data = await response.json();
      result.style.display = 'block';
      result.innerHTML = `<h3>Match Score: ${data.score}%</h3><p>${data.summary}</p><p><strong>Matched skills:</strong> ${data.matched_skills.join(', ') || 'None'}</p><p><strong>Missing skills:</strong> ${data.missing_skills.join(', ') || 'None'}</p>`;
    });
  </script>
</body>
</html>
"""


def extract_text_from_file(file_path: str) -> str:
    ext = Path(file_path).suffix.lower()
    if ext == ".pdf":
        reader = PdfReader(file_path)
        texts = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(texts)
    if ext == ".docx":
        document = Document(file_path)
        return "\n".join(paragraph.text for paragraph in document.paragraphs if paragraph.text)
    raise ValueError("Unsupported file type")


@app.get("/", response_class=HTMLResponse)
def home() -> HTMLResponse:
    return HTMLResponse(HTML_PAGE)


@app.post("/analyze")
def analyze(resume: UploadFile = File(...), job_description: str = Form(...)):
    temp_path = f"/tmp/{resume.filename}"
    with open(temp_path, "wb") as handle:
        handle.write(resume.file.read())

    try:
        resume_text = extract_text_from_file(temp_path)
        result = analyze_resume(resume_text, job_description)
        return result
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)
