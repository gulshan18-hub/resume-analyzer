// Handle file input change
document.getElementById('resume').addEventListener('change', function(e) {
    const wrapper = this.parentElement;
    if (this.files.length > 0) {
        wrapper.classList.add('has-file');
        const filename = this.files[0].name;
        const label = wrapper.querySelector('.file-label');
        label.textContent = `✓ ${filename}`;
    } else {
        wrapper.classList.remove('has-file');
        this.parentElement.querySelector('.file-label').textContent = 'Choose PDF or DOCX file';
    }
});

// Handle form submission
document.getElementById('analyzeForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const resume = document.getElementById('resume').files[0];
    const jobDescription = document.getElementById('jobDescription').value.trim();
    
    // Validation
    if (!resume) {
        showError('Please select a resume file');
        return;
    }
    
    if (!jobDescription) {
        showError('Please enter a job description');
        return;
    }
    
    // Prepare form data
    const formData = new FormData();
    formData.append('resume', resume);
    formData.append('job_description', jobDescription);
    
    // Show loading state
    showLoading();
    
    try {
        const response = await fetch('/api/analyze', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            showError(data.error || 'An error occurred during analysis');
            return;
        }
        
        // Display results
        displayResults(data);
    } catch (error) {
        showError('Failed to connect to the server. Make sure the backend is running on port 5000.');
        console.error('Error:', error);
    }
});

function showLoading() {
    document.getElementById('analyzeForm').style.display = 'none';
    document.getElementById('loadingSpinner').style.display = 'block';
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('errorSection').style.display = 'none';
}

function showError(message) {
    document.getElementById('analyzeForm').style.display = 'block';
    document.getElementById('loadingSpinner').style.display = 'none';
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('errorSection').style.display = 'block';
    document.getElementById('errorText').textContent = message;
}

function displayResults(data) {
    const results = data.match_results;
    const resumeInfo = data.resume_info;
    
    // Update score section
    document.getElementById('overallScore').textContent = results.overall_score;
    document.getElementById('matchLevel').textContent = results.match_level;
    
    // Update resume information
    document.getElementById('resumeEmail').textContent = resumeInfo.email;
    document.getElementById('resumePhone').textContent = resumeInfo.phone;
    
    // Display skills found in resume
    const skillsContainer = document.getElementById('resumeSkills');
    skillsContainer.innerHTML = '';
    if (resumeInfo.skills.length > 0) {
        resumeInfo.skills.forEach(skill => {
            const tag = document.createElement('span');
            tag.className = 'skill-tag';
            tag.textContent = skill;
            skillsContainer.appendChild(tag);
        });
    } else {
        skillsContainer.innerHTML = '<span style="color: var(--text-light);">No skills detected</span>';
    }
    
    // Display matched skills
    const matchedSkillsContainer = document.getElementById('matchedSkills');
    matchedSkillsContainer.innerHTML = '';
    if (results.matched_skills.length > 0) {
        results.matched_skills.forEach(skill => {
            const tag = document.createElement('span');
            tag.className = 'skill-tag';
            tag.style.background = '#ecfdf5';
            tag.style.color = 'var(--success-color)';
            tag.style.borderColor = 'var(--success-color)';
            tag.textContent = skill;
            matchedSkillsContainer.appendChild(tag);
        });
    } else {
        matchedSkillsContainer.innerHTML = '<span style="color: var(--text-light);">No matched skills</span>';
    }
    
    // Display missing skills
    const missingSkillsContainer = document.getElementById('missingSkills');
    missingSkillsContainer.innerHTML = '';
    if (results.missing_skills.length > 0) {
        results.missing_skills.forEach(skill => {
            const tag = document.createElement('span');
            tag.className = 'skill-tag';
            tag.style.background = '#fef3c7';
            tag.style.color = 'var(--warning-color)';
            tag.style.borderColor = 'var(--warning-color)';
            tag.textContent = skill;
            missingSkillsContainer.appendChild(tag);
        });
    } else {
        missingSkillsContainer.innerHTML = '<span style="color: var(--text-light);">All required skills are present!</span>';
    }
    
    // Display recommendations
    const recommendationsContainer = document.getElementById('recommendations');
    recommendationsContainer.innerHTML = '';
    results.recommendations.forEach(rec => {
        const li = document.createElement('li');
        li.textContent = rec;
        recommendationsContainer.appendChild(li);
    });
    
    // Show results section
    document.getElementById('analyzeForm').style.display = 'none';
    document.getElementById('loadingSpinner').style.display = 'none';
    document.getElementById('resultsSection').style.display = 'block';
    document.getElementById('errorSection').style.display = 'none';
}

function resetForm() {
    document.getElementById('analyzeForm').reset();
    document.getElementById('resume').parentElement.classList.remove('has-file');
    document.getElementById('resume').parentElement.querySelector('.file-label').textContent = 'Choose PDF or DOCX file';
    
    document.getElementById('analyzeForm').style.display = 'block';
    document.getElementById('loadingSpinner').style.display = 'none';
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('errorSection').style.display = 'none';
}
