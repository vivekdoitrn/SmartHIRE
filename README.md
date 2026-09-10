# SmartHIRE

A lightweight Flask web app that compares a candidate's resume against a job description and returns a transparent, explainable skill-match score — no black-box scoring, just a clear breakdown of what matched and what didn't.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-000000?logo=flask&logoColor=white)
![Status](https://img.shields.io/badge/status-active-2FE0B8)

## Overview

SmartHIRE takes a resume (PDF) and a job description (plain text) and tells you how well they line up. It extracts recognizable skills from both, compares them, and shows a percentage match score along with exactly which required skills were found on the resume and which were missing — so the result is easy to explain to a recruiter or hiring manager, rather than being an opaque number.

## Features

- 📄 **PDF resume upload** through a simple web form
- ✍️ **Dynamic job descriptions** — paste any job description per request; nothing is hardcoded
- 🧩 **Shared skill vocabulary** used consistently to detect skills in both the resume and the job description
- 🔠 **Case-insensitive matching** ("PYTHON", "Python", and "python" are treated the same)
- 🎯 **Boundary-aware matching** using regex, avoiding false positives from naive substring checks
- 📊 **Explainable results** — Required, Matched, and Missing skills, plus an overall match score
- 🙂 **Basic name extraction** from the resume's first non-empty line
- 🎨 **Modern, responsive dark-themed UI** for both the upload and results pages

## How It Works

```mermaid
flowchart TD
    A[Resume PDF] --> C[Text Extraction<br/>pdfplumber]
    B[Job Description Text] --> D[Required Skill Extraction<br/>SKILL_VOCABULARY]
    C --> E[Resume Skill Extraction<br/>SKILL_VOCABULARY]
    E --> F[Skill Comparison]
    D --> F
    F --> G[Match Score +<br/>Matched / Missing Skills]
    G --> H[Results Page]
```

**Flow summary:**
1. The recruiter uploads a resume PDF and pastes a job description.
2. `resume_parser.py` extracts the raw text from the PDF using `pdfplumber` and pulls out the candidate's name and detected skills.
3. `job_matcher.py` scans the job description text using the same skill-detection logic to determine that job's required skills.
4. The two skill sets are compared to calculate matched and missing skills and an overall score.
5. `app.py` renders `result.html` with the full breakdown.

## Skill Matching Logic

Both the resume and the job description are checked against one shared list, `SKILL_VOCABULARY`, defined in `job_matcher.py`. This keeps detection consistent — the same logic decides what counts as a skill everywhere in the app.

Matching is done with a **boundary-aware regex** rather than a plain substring check. A skill only counts as found if it isn't glued to other letters or digits on either side. This avoids false positives such as:

| Text | Skill checked | Naive substring match | SmartHIRE's boundary-aware match |
|---|---|---|---|
| "3 years of Java experience" | `Java` | ✅ Match | ✅ Match |
| "Experience with JavaScript" | `Java` | ❌ False match | ✅ Correctly no match |
| "Familiar with NLP techniques" | `NLP` | ✅ Match | ✅ Match |
| "The file was UNLPacked" | `NLP` | ❌ False match | ✅ Correctly no match |

Multi-word skills (e.g. "Machine Learning", "Power BI") and symbol-based skills (e.g. "C++") are matched as whole phrases, not split into individual words.

## Results

For every submission, the results page shows:

- **Required Skills** — everything recognized from the job description
- **Matched Skills** — required skills also found on the resume
- **Missing Skills** — required skills not found on the resume
- **Match Score** — `(matched skills ÷ required skills) × 100`, rounded to two decimal places

If no recognizable skills are found in the job description, the app returns a score of `0` with empty skill lists instead of crashing.

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| PDF text extraction | pdfplumber |
| Skill matching | Python `re` (regular expressions) |
| Templating | Jinja2 (via Flask) |
| Frontend | HTML5, CSS3 |

## Project Structure

SmartHIRE/
 ├── app.py               # Flask routes (upload + results)
 ├── job_matcher.py        # Skill vocabulary, extraction, and scoring logic
 ├── resume_parser.py      # PDF text extraction + name/skill parsing
 ├── templates/
 │   ├── index.html         # Upload page
 │   └── result.html        # Results page
 ├── static/
 │   └── style.css          # Shared styling for both pages
 ├── uploads/               # Created automatically; stores uploaded resumes
 └── README.md  


## Installation

**Windows setup:**

```bash
# 1. Clone the repository
git clone https://github.com/vivekdoitrn/SmartHIRE.git
cd SmartHIRE

# 2. Create a virtual environment
python -m venv venv

# 3. Activate it
venv\Scripts\activate

# 4. Install dependencies
pip install flask pdfplumber
```

## Running the Application

```bash
python app.py
```

Flask will start a local development server. Open your browser to:

[http://127.0.0.1:5000](http://127.0.0.1:5000)


Upload a PDF resume, paste a job description, and submit to see the match results.

## Screenshots

**Upload page**

![Upload page](screenshots/upload-page.png)

**Results page**

![Results page](screenshots/results-page.png)

## Limitations

- Skill detection is limited to the predefined `SKILL_VOCABULARY` list — it doesn't understand skills outside that list.
- Name extraction assumes the candidate's name is the first non-empty line of the resume, which may not hold for every resume format.
- Only PDF resumes are supported.
- No database — nothing is stored or tracked between sessions; each upload is processed independently.
- Uploaded files are saved to the `uploads/` folder but are not automatically cleaned up.
- No authentication or multi-user support.

## Future Improvements

- Expand `SKILL_VOCABULARY` to cover a much wider range of skills
- Explore NLP-based skill extraction for skills outside the fixed vocabulary
- Improve name and contact-info extraction with more robust parsing
- Allow configurable/weighted job requirements (e.g. "must-have" vs. "nice-to-have")
- Support additional resume formats (e.g. DOCX)

## Attribution

This project is based on the open-source project:

**https://github.com/AshutoshPant128/AI-Based-Resume-Screening-System-Using-Python-NLP-Flask**

The original project provided the foundational concept of a Flask-based resume screening tool. This version (SmartHIRE) modifies and extends that foundation with:

- A dynamic, user-supplied job description instead of a hardcoded one
- A shared, boundary-aware skill vocabulary and matching system
- Explainable results (required/matched/missing skills)
- Improved resume name extraction
- A fully redesigned frontend (HTML/CSS)

This project does not claim to be built from scratch — it is a modification and extension of the original repository above.

## License

No `LICENSE` file was included among the project files reviewed for this README, and the license terms of the original upstream repository could not be independently confirmed. **Please check the original repository directly for its license** and add an appropriate `LICENSE` file to this project before distributing or open-sourcing it, to ensure proper compliance with the original author's terms.