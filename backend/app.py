import os
import tempfile
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from pathlib import Path
from resume_parser import ResumeParser
from job_matcher import JobMatcher

app = Flask(__name__)
CORS(app)

# Allowed file extensions
ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc'}


def allowed_file(filename):
    """Check if file has allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def serve_frontend():
    """Serve the main HTML page."""
    return send_from_directory('../frontend', 'index.html')


@app.route('/<path:path>')
def serve_static(path):
    """Serve static files (CSS, JS)."""
    return send_from_directory('../frontend', path)


@app.route('/api/analyze', methods=['POST'])
def analyze_resume():
    """
    API endpoint to analyze resume against job description.
    
    Expected form data:
    - resume: File upload (PDF or DOCX)
    - job_description: Text field with job description
    """
    try:
        # Validate inputs
        if 'resume' not in request.files:
            return jsonify({'error': 'No resume file provided'}), 400
        
        if 'job_description' not in request.form or not request.form['job_description'].strip():
            return jsonify({'error': 'No job description provided'}), 400
        
        resume_file = request.files['resume']
        job_description = request.form['job_description']
        
        # Validate file
        if resume_file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(resume_file.filename):
            return jsonify({'error': 'File type not supported. Please upload PDF or DOCX'}), 400
        
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=Path(resume_file.filename).suffix) as temp_file:
            resume_file.save(temp_file.name)
            temp_file_path = temp_file.name
        
        try:
            # Extract resume text
            resume_text = ResumeParser.extract_text(temp_file_path)
            
            # Parse resume structure
            parsed_resume = ResumeParser.parse_resume(resume_text)
            
            # Score against job description
            match_results = JobMatcher.score_match(resume_text, job_description)
            
            # Compile response
            response = {
                'success': True,
                'resume_info': {
                    'email': parsed_resume['email'],
                    'phone': parsed_resume['phone'],
                    'skills': parsed_resume['skills'],
                    'experience_summary': parsed_resume['experience_summary'],
                    'education_summary': parsed_resume['education_summary']
                },
                'match_results': match_results
            }
            
            return jsonify(response), 200
        
        finally:
            # Clean up temporary file
            if os.path.exists(temp_file_path):
                os.remove(temp_file_path)
    
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({'status': 'ok'}), 200


if __name__ == '__main__':
    # Use debug mode only in development
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=debug_mode, host='0.0.0.0', port=port)
