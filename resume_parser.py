import pdfplumber
import re
from job_matcher import extract_skills_from_text

def parse_resume(filepath):
    with pdfplumber.open(filepath) as pdf:
        text = " ".join([page.extract_text() for page in pdf.pages if page.extract_text()])
    
    # The name is usually the first line of the resume.
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    name = lines[0] if lines else "Unknown"
    
    # Use the same shared vocabulary used for job descriptions,
    # so resume skill detection stays consistent across the app.
    found_skills = extract_skills_from_text(text)
    
    return {"name": name, "skills": found_skills}