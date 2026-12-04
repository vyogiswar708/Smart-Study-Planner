from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path
from datetime import datetime, date

app = Flask(__name__)
app.secret_key = "study-planner-demo-secret"
DB = Path(__file__).with_name("study_planner.db")

def connect():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject TEXT NOT NULL,
                title TEXT NOT NULL,
                due_date TEXT NOT NULL,
                priority TEXT NOT NULL DEFAULT 'Medium',
                notes TEXT DEFAULT '',
                completed INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL
            )
        """)
        count = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
        if count == 0:
            today = date.today()
            demo = [
                ("Mathematics", "Revise integration", today.isoformat(), "High", "Practice 10 problems", 0),
                ("Computer Science", "Read database normalization", today.isoformat(), "Medium", "Review 1NF, 2NF and 3NF", 0),
                ("English", "Prepare presentation notes", date.fromordinal(today.toordinal()+2).isoformat(), "Low", "Draft an introduction", 1),
            ]
            for subject, title, due, priority, notes, completed in demo:
                conn.execute("""INSERT INTO tasks
                    (subject,title,due_date,priority,notes,completed,created_at)
                    VALUES (?,?,?,?,?,?,?)""",
                    (subject,title,due,priority,notes,completed,datetime.now().isoformat(timespec="minutes")))

@app.route("/")
def index():
    filter_by = request.args.get("filter", "all")
    search = request.args.get("q", "").strip()
    sql = "SELECT * FROM tasks WHERE 1=1"
    params = []
    if filter_by == "pending":
        sql += " AND completed=0"
    elif filter_by == "completed":
        sql += " AND completed=1"
    if search:
        sql += " AND (subject LIKE ? OR title LIKE ? OR notes LIKE ?)"
        term = f"%{search}%"
        params += [term, term, term]
    sql += " ORDER BY completed ASC, due_date ASC, CASE priority WHEN 'High' THEN 1 WHEN 'Medium' THEN 2 ELSE 3 END"
    with connect() as conn:
        tasks = conn.execute(sql, params).fetchall()
        total = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
        done = conn.execute("SELECT COUNT(*) FROM tasks WHERE completed=1").fetchone()[0]
        pending = total - done
        subjects = conn.execute("SELECT COUNT(DISTINCT subject) FROM tasks").fetchone()[0]
    progress = round((done / total) * 100) if total else 0
    return render_template("index.html", tasks=tasks, filter_by=filter_by, q=search,
                           total=total, done=done, pending=pending, subjects=subjects, progress=progress)

@app.route("/add", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        subject = request.form.get("subject", "").strip()
        title = request.form.get("title", "").strip()
        due_date = request.form.get("due_date", "").strip()
        priority = request.form.get("priority", "Medium")
        notes = request.form.get("notes", "").strip()
        if not subject or not title or not due_date:
            flash("Please fill in subject, task name and due date.", "error")
            return render_template("form.html", task=request.form, page_title="Add a study task")
        if priority not in ("Low", "Medium", "High"):
            priority = "Medium"
        with connect() as conn:
            conn.execute("""INSERT INTO tasks(subject,title,due_date,priority,notes,created_at)
                            VALUES(?,?,?,?,?,?)""",
                         (subject,title,due_date,priority,notes,datetime.now().isoformat(timespec="minutes")))
        flash("Study task added successfully!", "success")
        return redirect(url_for("index"))
    return render_template("form.html", task={}, page_title="Add a study task")

@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    with connect() as conn:
        task = conn.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
    if task is None:
        flash("Task not found.", "error")
        return redirect(url_for("index"))
    if request.method == "POST":
        subject = request.form.get("subject", "").strip()
        title = request.form.get("title", "").strip()
        due_date = request.form.get("due_date", "").strip()
        priority = request.form.get("priority", "Medium")
        notes = request.form.get("notes", "").strip()
        if not subject or not title or not due_date:
            flash("Please fill in subject, task name and due date.", "error")
            return render_template("form.html", task=request.form, page_title="Edit study task")
        with connect() as conn:
            conn.execute("""UPDATE tasks SET subject=?, title=?, due_date=?, priority=?, notes=?
                            WHERE id=?""", (subject,title,due_date,priority,notes,task_id))
        flash("Task updated successfully!", "success")
        return redirect(url_for("index"))
    return render_template("form.html", task=task, page_title="Edit study task")

@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    with connect() as conn:
        row = conn.execute("SELECT completed FROM tasks WHERE id=?", (task_id,)).fetchone()
        if row:
            conn.execute("UPDATE tasks SET completed=? WHERE id=?", (0 if row["completed"] else 1, task_id))
            flash("Task status updated.", "success")
    return redirect(request.referrer or url_for("index"))

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    with connect() as conn:
        conn.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    flash("Task deleted.", "success")
    return redirect(url_for("index"))

@app.route("/clear-completed", methods=["POST"])
def clear_completed():
    with connect() as conn:
        conn.execute("DELETE FROM tasks WHERE completed=1")
    flash("Completed tasks cleared.", "success")
    return redirect(url_for("index"))

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
