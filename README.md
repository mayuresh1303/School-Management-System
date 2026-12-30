# School Management System

A web-based school administration project made with **Python, Flask and SQLite**, designed to run in PyCharm.

## Features
- Dashboard: student, teacher, class and fee summaries
- Student registration, directory and delete option
- Teacher records with subject and contact details
- Daily attendance: Present, Absent or Late
- Fee payment entry and payment history
- SQLite database is created automatically
- Responsive interface for desktop and mobile
- Basic automated tests

## Run in PyCharm (Windows)
1. Extract this ZIP and open the `school_management_system` folder in PyCharm.
2. Open PyCharm Terminal and run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

3. Open **http://127.0.0.1:5000** in your browser.

## Run tests

```powershell
python -m unittest discover -s tests -v
```

## GitHub upload

Create an empty repository named `school-management-system`, then run:

```powershell
git init
git add .
git commit -m "Initial commit - School Management System"
git branch -M main
git remote add origin https://github.com/mayuresh1303/school-management-system.git
git push -u origin main
```

## Project structure

```text
school_management_system/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/  (dashboard, students, teachers, attendance, fees)
├── static/style.css
├── screenshots/dashboard-preview.png
└── tests/test_app.py
```

## Important
This is an educational starter project, not production-ready school software. Before real deployment, add secure login, role permissions, CSRF protection, backups and audit logging.

**Author:** Mayuresh Shinde
