# TAT & Delay Tracker (M Flow — sample)

Operational delay and turnaround-time (TAT) monitoring application: section-wise delays, work exceeding TAT, and delay history for analysis.

> This is a cleaned-up sample version of a workplace project. It uses demo data only — no company or employee data is included. In production this ran with Microsoft SQL Server and Waitress; this sample uses SQLite so anyone can run it locally.

## Features
- Section-wise delay tracking
- Automatic flagging of work exceeding TAT
- Delay reasons recorded for long-term analysis
- Summary report: average TAT and delay count by section
- History kept for recurring-delay investigation

## Tech used
- Python
- Flask (Waitress in production)
- HTML, CSS, JavaScript
- Microsoft SQL Server (SQLite in this sample)

## Run locally
```bash
pip install -r requirements.txt
python app.py
```
Then open http://127.0.0.1:5000

For production-style serving with Waitress:
```bash
waitress-serve --port=5000 app:app
```

## Database
Main table: `jobs` (id, section, started_at, completed_at, tat_hours, delay_reason)
See `schema.sql` for the full structure.

## What I learned
- Calculating TAT from timestamps instead of manual entry
- Designing reports that help find recurring delay reasons
- Using SQL aggregation for section-wise summaries

## Author
Abhishek Manoj — Software Engineer, Kerala, India
LinkedIn: https://www.linkedin.com/in/abhishek-manoj-918495448/
GitHub: https://github.com/abhishek-manoj-dev
