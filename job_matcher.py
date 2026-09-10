# job_matcher.py
import re

# General vocabulary of skills the application knows how to recognize.
# This is NOT tied to any single job - it's just what we can detect.
SKILL_VOCABULARY = [
    "Python",
    "C++",
    "Java",
    "SQL",
    "Excel",
    "Power BI",
    "Tableau",
    "Machine Learning",
    "Data Science",
    "NLP",
    "Flask",
    "FastAPI",
]


def extract_skills_from_text(text):
    """
    Scan any text (job description OR resume text) and return the
    standardized skill names (from SKILL_VOCABULARY) found in it.

    Case-insensitive. Multi-word skills are kept intact because we
    check for the whole phrase, not split words.

    Unlike simple substring checking (skill in text), this makes sure
    the skill appears as its own standalone word/phrase, not glued to
    other letters or digits. This avoids false positives such as
    "NLP" matching inside "UNLPacked", or "Java" matching inside
    "JavaScript".
    """
    text_lower = text.lower()
    found_skills = []

    for skill in SKILL_VOCABULARY:
        skill_lower = skill.lower()

        # Build a pattern that requires the skill to NOT be directly
        # touching a letter or digit on either side.
        # (?<![a-z0-9]) = nothing alphanumeric right before the skill
        # (?![a-z0-9])  = nothing alphanumeric right after the skill
        # This works for normal words ("java") AND symbol-based skills
        # ("c++") where a \b word-boundary wouldn't behave correctly.
        pattern = r'(?<![a-z0-9])' + re.escape(skill_lower) + r'(?![a-z0-9])'

        if re.search(pattern, text_lower):
            found_skills.append(skill)

    return found_skills


def match_resume_with_job(parsed_resume, job_description):
    # Step 1: figure out what this specific job actually requires
    required_skills = extract_skills_from_text(job_description)

    # Handle the case where no recognizable skills were found in the job description
    if not required_skills:
        return {
            "score": 0.0,
            "required_skills": [],
            "matched_skills": [],
            "missing_skills": [],
        }

    # Step 2: compare against resume skills (case-insensitive)
    resume_skills_lower = set(skill.lower() for skill in parsed_resume['skills'])
    matched_skills = [skill for skill in required_skills if skill.lower() in resume_skills_lower]
    missing_skills = [skill for skill in required_skills if skill not in matched_skills]

    # Step 3: calculate score
    match_score = (len(matched_skills) / len(required_skills)) * 100

    return {
        "score": round(match_score, 2),
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
    }