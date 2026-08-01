# Resume Analyzer

A web-based application that analyzes resumes against job descriptions to provide matching scores, skill analysis, and actionable recommendations.

## Features

- **Resume Upload**: Support for PDF and DOCX file formats
- **Job Description Matching**: Compare resumes against job descriptions
- **Match Score**: Get an overall match percentage (0-100)
- **Skill Extraction**: Automatically identify skills from resume and job description
- **Gap Analysis**: See which required skills are missing from your resume
- **Recommendations**: Receive actionable suggestions to improve your job fit

## Project Structure

```
resume-analyzer/
├── backend/
│   ├── app.py              # Flask application
│   ├── resume_parser.py    # Resume text extraction and parsing
│   ├── job_matcher.py      # Job description matching logic
│   └── requirements.txt    # Python dependencies
└── frontend/
    ├── index.html          # Main HTML page
    ├── styles.css          # Styling
    └── script.js           # Client-side logic
```

## Installation

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Flask application:
   ```bash
   python app.py
   ```

4. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

1. **Upload Resume**: Click on the file upload area and select a PDF or DOCX file
2. **Enter Job Description**: Paste the job description text into the text area
3. **Analyze**: Click the "Analyze Resume" button
4. **Review Results**: 
   - See your overall match score
   - Check which skills you have that match the job
   - Identify missing skills
   - Read recommendations for improvement

## How It Works

### Resume Parsing
- Extracts text from PDF and DOCX files
- Identifies contact information (email, phone)
- Recognizes technical and soft skills
- Extracts experience and education sections

### Job Matching Algorithm
- Analyzes keyword overlap between resume and job description
- Compares required skills with resume skills
- Calculates weighted score (40% keywords, 60% skills)
- Generates personalized recommendations

### Match Levels
- **Excellent (80-100%)**: Strong alignment with the job requirements
- **Good (60-79%)**: Good fit with minor skill gaps
- **Fair (40-59%)**: Moderate fit; significant skill gaps
- **Needs Work (0-39%)**: Limited alignment with requirements

## Supported Skills

The analyzer recognizes common technical and soft skills including:
- **Languages**: Python, Java, JavaScript, C++, C#, Ruby, PHP, Go, Rust, Kotlin
- **Web**: HTML, CSS, React, Angular, Vue, Node.js, Express, Django, Flask
- **Databases**: SQL, MySQL, PostgreSQL, MongoDB, Redis, Elasticsearch
- **Cloud & DevOps**: AWS, Azure, GCP, Docker, Kubernetes, Jenkins, Git
- **Data Science**: Machine Learning, TensorFlow, PyTorch, Pandas, NumPy
- **Soft Skills**: Communication, Leadership, Teamwork, Problem-solving

## Dependencies

- **Flask**: Web framework
- **Flask-CORS**: Cross-Origin Resource Sharing support
- **python-docx**: DOCX file parsing
- **PyPDF2**: PDF file parsing
- **requests**: HTTP library

## Troubleshooting

### Port 5000 Already in Use
If port 5000 is already in use, modify `app.py`:
```python
app.run(debug=True, port=8000)  # Use a different port
```

### File Upload Issues
- Ensure file is in PDF or DOCX format
- Check file size (should be reasonable for text extraction)
- Try with a simpler document first

### No Skills Detected
The analyzer looks for common skill keywords. If your resume uses different terminology, it may not be recognized. Consider using industry-standard skill names.

## Future Enhancements

- ATS (Applicant Tracking System) score
- PDF export of analysis results
- Resume optimization suggestions
- Multiple file upload and batch analysis
- User authentication and saved analyses
- More advanced NLP-based skill extraction
- Integration with job boards

## License

This project is open source and available for personal use.

## Support

For issues or suggestions, please create an issue or contact the development team.
