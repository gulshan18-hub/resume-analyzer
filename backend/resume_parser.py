import re
from pathlib import Path
from PyPDF2 import PdfReader
from docx import Document


class ResumeParser:
    """Extract text and structure from resume files (PDF and DOCX)."""
    
    @staticmethod
    def extract_from_pdf(file_path):
        """Extract text from PDF file."""
        text = []
        try:
            with open(file_path, 'rb') as file:
                reader = PdfReader(file)
                for page_num, page in enumerate(reader.pages):
                    page_text = page.extract_text()
                    if page_text:
                        text.append(page_text)
        except Exception as e:
            raise ValueError(f"Error reading PDF: {str(e)}")
        
        return "\n".join(text)
    
    @staticmethod
    def extract_from_docx(file_path):
        """Extract text from DOCX file."""
        text = []
        try:
            doc = Document(file_path)
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    text.append(paragraph.text)
        except Exception as e:
            raise ValueError(f"Error reading DOCX: {str(e)}")
        
        return "\n".join(text)
    
    @staticmethod
    def extract_text(file_path):
        """Extract text from resume file (PDF or DOCX)."""
        file_path = Path(file_path)
        suffix = file_path.suffix.lower()
        
        if suffix == '.pdf':
            return ResumeParser.extract_from_pdf(file_path)
        elif suffix in ['.docx', '.doc']:
            return ResumeParser.extract_from_docx(file_path)
        else:
            raise ValueError(f"Unsupported file format: {suffix}")
    
    @staticmethod
    def parse_resume(resume_text):
        """Extract structured information from resume text."""
        resume_text = resume_text.lower()
        
        # Extract email
        email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', resume_text)
        email = email_match.group(0) if email_match else "Not found"
        
        # Extract phone (basic pattern)
        phone_match = re.search(r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}', resume_text)
        phone = phone_match.group(0) if phone_match else "Not found"
        
        # Extract skills (look for common skill keywords)
        skills = ResumeParser._extract_skills(resume_text)
        
        # Extract experience summary
        experience_section = ResumeParser._extract_section(resume_text, ['experience', 'work history', 'professional experience'])
        
        # Extract education
        education_section = ResumeParser._extract_section(resume_text, ['education', 'academic'])
        
        return {
            'email': email,
            'phone': phone,
            'skills': skills,
            'experience_summary': experience_section[:500] if experience_section else "Not found",
            'education_summary': education_section[:500] if education_section else "Not found",
            'full_text': resume_text
        }
    
    @staticmethod
    def _extract_skills(text):
        """Extract common technical and soft skills from resume text."""
        common_skills = [
            'python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 'go', 'rust', 'kotlin',
            'html', 'css', 'react', 'angular', 'vue', 'node.js', 'express', 'django', 'flask',
            'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch',
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'gitlab', 'github',
            'git', 'linux', 'windows', 'unix', 'agile', 'scrum', 'rest api', 'graphql',
            'machine learning', 'tensorflow', 'pytorch', 'pandas', 'numpy', 'scikit-learn',
            'communication', 'leadership', 'teamwork', 'problem-solving', 'analytical'
        ]
        
        found_skills = set()
        for skill in common_skills:
            if re.search(r'\b' + re.escape(skill) + r'\b', text):
                found_skills.add(skill.title())
        
        return sorted(list(found_skills))
