# StudyFlow — Smart Study Planner

A complete beginner-friendly study planner built with Python, Flask, SQLite, HTML and CSS.

## Features
- Dashboard with total, pending, completed task and subject counts
- Progress percentage that updates automatically
- Add, edit and delete study tasks
- Mark tasks complete/incomplete
- Search by subject, task title or notes
- Filter all, pending and completed tasks
- Set due date and priority
- Clear all completed tasks
- SQLite database is created automatically with sample demo tasks

## Requirements
- Windows 10/11
- Python 3.9+
- Flask (installed from requirements.txt)

## Run on Windows PowerShell

Open PowerShell in this project folder.

```powershell
py -m venv venv
```

Activate the environment:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

Install Flask using Python's module runner (recommended):

```powershell
python -m pip install -r requirements.txt
```

Start the application:

```powershell
python app.py
```

Open the browser:

http://127.0.0.1:5000

Stop the server with Ctrl+C in the terminal.

## If PowerShell blocks pip.exe
Do not run `pip.exe` directly. Use:

```powershell
python -m pip install Flask
```

If Windows Application Control blocks Python/pip installation too, use an approved personal computer or ask the device administrator to allow Python and Flask. Do not attempt to bypass an organisation's security controls.

## Demo flow
1. Open the dashboard. Three sample tasks appear on first run.
2. Click **Add task**, enter subject, title, due date and priority, then save.
3. Use the search field to search for a task or subject.
4. Use All tasks / Pending / Completed filters.
5. Click the circle to mark a task complete. The progress percentage changes.
6. Click Edit to update a task.
7. Click Delete to remove a task.
8. Click Clear completed tasks to remove completed tasks.

## Project structure

```text
smart_study_planner/
├── app.py
├── requirements.txt
├── README.md
├── study_planner.db  (created automatically on first run)
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── form.html
│   └── about.html
└── static/
    └── style.css
```

## Notes
This is a local educational demo. It does not require an internet connection for app functionality; Google Fonts are optional visual styling. Data is stored locally in `study_planner.db`.
