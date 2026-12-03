# Online Examination Platform
A runnable exam API with candidate registration, question bank, timed-exam-ready question retrieval, answer submission, and automatic scoring. Flask + SQLite keeps setup simple; a React frontend can consume the JSON API.

## Run
`pip install -r requirements.txt`, `python app.py`. API starts at http://127.0.0.1:5003.
Endpoints: GET /api/questions, POST /api/submit (JSON: {candidate, answers:{question_id: option_index}}), GET /api/results.
