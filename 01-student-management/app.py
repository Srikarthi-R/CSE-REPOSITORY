from flask import Flask, request, redirect, render_template_string, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "replace-this-development-key"
DB = Path(__file__).with_name("students.db")
PAGE = """
<!doctype html><title>Student Manager</title>
<style>body{font:16px system-ui;max-width:850px;margin:40px auto;padding:0 18px;background:#f5f7fb}h1{color:#183153}form,.item{background:white;padding:16px;margin:12px 0;border-radius:10px;box-shadow:0 2px 8px #0001}input{padding:9px;margin:4px}button{padding:9px 14px;background:#2457a7;color:white;border:0;border-radius:6px}a{color:#2457a7}</style>
<h1>Student Management</h1><form method="post" action="/add"><input name="name" placeholder="Student name" required><input name="email" type="email" placeholder="Email" required><input name="course" placeholder="Course" required><button>Add student</button></form>
{% for s in students %}<div class="item"><b>{{s[1]}}</b> · {{s[2]}} · {{s[3]}} <form style="display:inline;box-shadow:none;padding:0" method="post" action="/delete/{{s[0]}}"><button>Delete</button></form></div>{% else %}<p>No students yet.</p>{% endfor %}
"""
def db():
    con=sqlite3.connect(DB); con.execute("""CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL, course TEXT NOT NULL)"""); return con
@app.get("/")
def index():
    with db() as con: rows=con.execute("SELECT * FROM students ORDER BY name").fetchall()
    return render_template_string(PAGE, students=rows)
@app.post("/add")
def add():
    try:
        with db() as con: con.execute("INSERT INTO students(name,email,course) VALUES(?,?,?)",(request.form["name"].strip(),request.form["email"].strip(),request.form["course"].strip()))
    except sqlite3.IntegrityError: return "That email is already registered.", 409
    return redirect("/")
@app.post("/delete/<int:student_id>")
def delete(student_id):
    with db() as con: con.execute("DELETE FROM students WHERE id=?",(student_id,))
    return redirect("/")
if __name__ == "__main__": app.run(port=5001, debug=True)
