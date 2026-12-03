# AI Resume Analyzer
A lightweight NLP-style resume analyzer. Extracts text from TXT files and compares skills/keywords against a job description, returning a transparent match score and missing terms.

## Run
`pip install -r requirements.txt`; `python app.py`; visit http://127.0.0.1:5002.
Upload plain-text .txt resumes. For PDF/DOCX support, add a vetted parser such as pypdf or python-docx. The score is advisory, not a hiring decision.
