# Question Bank Management and Automatic Quiz Generation System

## Run on Windows (Command Prompt, Python 3.10+, internet needed for Bootstrap and Chart.js)
    cd path\to\qbank
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python app.py
Open http://127.0.0.1:5000. The database and sample data are created on first run.
To reset, stop the app and delete qbank.db. To test: `python test_app.py`

Demo logins: admin / Admin@123, student / Student@123

## Structure
app.py (routes), schema.sql (database), init_db.py (sample data), templates/, static/, test_app.py

## Pages
- Login and register: student sign-up; admin uses the demo account.
- Admin dashboard: totals, two charts, recent attempts.
- Questions: search, filter, add, edit, delete.
- Subjects and settings: subjects, units, passing percentage.
- Students and Quiz history: performance and answer reviews.
- Student dashboard, quiz (1 minute per question) and result.

## Testing report (automated, all passed)
| Features | Result |
|---|---|
| Admin and student login, registration, password hashing, role block | Pass |
| Add, edit, delete, search, filter; incomplete question rejected | Pass |
| Quiz generation, shortage message, no repeats, answers hidden | Pass |
| Scoring, unanswered count, history, late submission | Pass |

Not automated, check by hand in a browser: countdown display, auto-submit, question navigation, charts, mobile layout.
Random order is checked only as "a second quiz uses the unseen questions".

## Limits
Sample data is 30 questions, 10 in Unit 1 of each subject. Add Unit 2 and 3 questions from the admin page.
Meant for local demonstration: change the demo passwords before any real use.
