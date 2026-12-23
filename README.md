# Student Task Tracker

A beginner-friendly mini project built with Python Flask and SQLite.

## Features
- Add a task
- View all tasks
- Mark a task as completed
- Undo task completion
- Delete a task
- View total, pending, and completed task counts
- Tasks are stored in a local SQLite database

## Requirements
- Python 3
- pip

## Run on Windows

Open a terminal in this project folder:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

To stop the server, press Ctrl+C in the terminal.

## Run with Docker

```bash
docker build -t student-task-tracker:v1 .
docker run -d --name task-tracker -p 5000:5000 student-task-tracker:v1
```

Open http://localhost:5000.

To stop and remove the container:

```bash
docker stop task-tracker
docker rm task-tracker
```

## Project structure

```text
student-task-tracker/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

Note: The SQLite database file (`tasks.db`) is created automatically when the application starts.
