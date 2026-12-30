

from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("todo.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    conn = sqlite3.connect("todo.db")
    tasks = conn.execute(
        "SELECT id, task FROM tasks WHERE completed = 0"
    ).fetchall()

    completed_tasks = conn.execute(
        "SELECT id, task FROM tasks WHERE completed = 1"
    ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        tasks=tasks,
        completed_tasks=completed_tasks
    )

@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task")
    if task:
        conn = sqlite3.connect("todo.db")
        conn.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
        conn.commit()
        conn.close()
    return redirect("/")

@app.route("/delete/<int:index>")
def delete_task(index):
    conn = sqlite3.connect("todo.db")
    conn.execute("DELETE FROM tasks WHERE id = ?", (index,))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/complete/<int:index>")
def complete_task(index):
    conn = sqlite3.connect("todo.db")
    conn.execute(
        "UPDATE tasks SET completed = 1 WHERE id = ?", (index,)
    )
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run()


