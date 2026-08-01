import re
from collections import Counter


class JobMatcher:
    """Match resume against job description and generate scoring."""
    
    @staticmethod
    def extract_keywords(text, min_length=3):
        """Extract meaningful keywords from text."""
        # Convert to lowercase and split into words
        words = re.findall(r'\b[a-z]+(?:\+{2})?(?:\.js|\.net)?\b', text.lower())
        
        # Filter out common stop words
        stop_words = {
            'the', 'and', 'or', 'but', 'is', 'a', 'an', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'as', 'be', 'have', 'has', 'we', 'you', 'i',
            'it', 'that', 'this', 'are', 'was', 'were', 'your', 'our', 'their', 'so'
        }
        
        filtered = [w for w in words if len(w) >= min_length and w not in stop_words]
        return filtered
    
    @staticmethod
    def score_match(resume_text, job_description):
        """
        Score how well a resume matches a job description.
        Returns a dict with overall score and detailed breakdown.
        """
        resume_text_lower = resume_text.lower()
        job_desc_lower = job_description.lower()
        
        # Extract keywords
        resume_keywords = JobMatcher.extract_keywords(resume_text)
        job_keywords = JobMatcher.extract_keywords(job_description)
        
        # Find matching keywords
        resume_counter = Counter(resume_keywords)
        job_counter = Counter(job_keywords)
        
        matched_keywords = []
        for keyword in job_counter.keys():
            if keyword in resume_counter:
                matched_keywords.append(keyword)
        
        # Extract skills from job description
        job_skills = JobMatcher._extract_skills_from_job(job_desc_lower)
        resume_skills = JobMatcher._extract_skills_from_resume(resume_text_lower)
        
        # Calculate skill match
        matched_skills = [s for s in resume_skills if s in job_skills]
        missing_skills = [s for s in job_skills if s not in resume_skills]
        
        # Calculate scores
        keyword_match_ratio = len(matched_keywords) / max(len(job_keywords), 1)
        skill_match_ratio = len(matched_skills) / max(len(job_skills), 1) if job_skills else 0.5
        
        # Weighted overall score
        overall_score = int((keyword_match_ratio * 0.4 + skill_match_ratio * 0.6) * 100)
        overall_score = min(100, max(0, overall_score))
        
        # Determine match level
        if overall_score >= 80:
            match_level = "Excellent"
        elif overall_score >= 60:
            match_level = "Good"
        elif overall_score >= 40:
            match_level = "Fair"
        else:
            match_level = "Needs Work"
        
        return {
            'overall_score': overall_score,
            'match_level': match_level,
            'matched_skills': list(set(matched_skills)),
            'missing_skills': list(set(missing_skills)),
            'keyword_coverage': len(matched_keywords),
            'total_keywords': len(job_keywords),
            'recommendations': JobMatcher._generate_recommendations(matched_skills, missing_skills, overall_score)
        }
    
    @staticmethod
    def _extract_skills_from_job(job_text):
        """Extract common skill keywords from job description."""
        common_skills = [
            'python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 'go', 'rust', 'kotlin',
            'html', 'css', 'react', 'angular', 'vue', 'node.js', 'nodejs', 'express', 'django', 'flask',
            'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch',
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'gitlab', 'github',
            'git', 'linux', 'windows', 'unix', 'agile', 'scrum', 'rest api', 'graphql',
            'machine learning', 'tensorflow', 'pytorch', 'pandas', 'numpy', 'scikit-learn',
            'communication', 'leadership', 'teamwork', 'problem-solving', 'analytical'
        ]
        
        found = []
        for skill in common_skills:
            if re.search(r'\b' + re.escape(skill) + r'\b', job_text):
                found.append(skill)
        return found
    
    @staticmethod
    def _extract_skills_from_resume(resume_text):
        """Extract common skill keywords from resume."""
        return JobMatcher._extract_skills_from_job(resume_text)
    
    @staticmethod
    def _generate_recommendations(matched_skills, missing_skills, score):
        """Generate actionable recommendations to improve match."""
        recommendations = []
        
        if score >= 80:
            recommendations.append("✓ Strong match! Your resume aligns well with this job description.")
        elif score >= 60:
            recommendations.append("✓ Good match! Consider highlighting your relevant experience more prominently.")
        elif score >= 40:
            recommendations.append("⚠ Fair match. Focus on acquiring or highlighting the missing skills below.")
        else:
            recommendations.append("⚠ Limited match. This role may require additional experience or skills.")
        
        if missing_skills:
            top_missing = sorted(missing_skills)[:3]
            recommendations.append(f"📌 Key missing skills: {', '.join(top_missing)}")
        
        if matched_skills:
            recommendations.append(f"✓ Highlight these strengths: {', '.join(matched_skills[:3])}")
        
        return recommendations
