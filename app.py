from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DATABASE = Path(__file__).with_name("tasks.db")


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0
            )
        """)


@app.route("/")
def home():
    with get_db_connection() as connection:
        tasks = connection.execute(
            "SELECT id, title, completed FROM tasks ORDER BY id DESC"
        ).fetchall()

    total = len(tasks)
    completed_count = sum(task["completed"] for task in tasks)
    pending_count = total - completed_count

    return render_template(
        "index.html",
        tasks=tasks,
        total=total,
        completed_count=completed_count,
        pending_count=pending_count
    )


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()

    if not title:
        flash("Please enter a task.")
        return redirect(url_for("home"))

    if len(title) > 120:
        flash("Task must be 120 characters or fewer.")
        return redirect(url_for("home"))

    with get_db_connection() as connection:
        connection.execute("INSERT INTO tasks (title) VALUES (?)", (title,))

    flash("Task added successfully.")
    return redirect(url_for("home"))


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    with get_db_connection() as connection:
        connection.execute(
            "UPDATE tasks SET completed = CASE completed WHEN 0 THEN 1 ELSE 0 END WHERE id = ?",
            (task_id,)
        )

    return redirect(url_for("home"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    with get_db_connection() as connection:
        connection.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    flash("Task deleted.")
    return redirect(url_for("home"))


if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000, debug=True)
