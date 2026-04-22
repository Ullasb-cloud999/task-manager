from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("tasks.db")
    conn.execute('''CREATE TABLE IF NOT EXISTS tasks
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  task TEXT,
                  priority TEXT,
                  status TEXT)''')
    conn.close()

@app.route('/')
def home():
    conn = sqlite3.connect("tasks.db")
    tasks = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()
    return render_template("index.html", tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task = request.form['task']
    priority = request.form['priority']

    conn = sqlite3.connect("tasks.db")
    conn.execute("INSERT INTO tasks (task, priority, status) VALUES (?, ?, ?)",
                 (task, priority, "Pending"))
    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/complete/<int:id>')
def complete(id):
    conn = sqlite3.connect("tasks.db")
    conn.execute("UPDATE tasks SET status='Done' WHERE id=?", (id,))
    conn.commit()
    conn.close()
    
    return redirect('/')

@app.route('/dashboard')
def dashboard():
    conn = sqlite3.connect("tasks.db")
    data = conn.execute("SELECT status, COUNT(*) FROM tasks GROUP BY status").fetchall()
    conn.close()

    return render_template("dashboard.html", data=data)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)