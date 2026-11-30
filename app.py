
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

import os

DATABASE = os.environ.get("DATABASE_PATH", "campus_complaints.db")


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            student_id TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            remarks TEXT DEFAULT ''
        )
    """)

    # Add remarks column to an existing database if it is missing
    columns = [
        row["name"]
        for row in conn.execute("PRAGMA table_info(complaints)").fetchall()
    ]

    if "remarks" not in columns:
        conn.execute("ALTER TABLE complaints ADD COLUMN remarks TEXT DEFAULT ''")

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["GET", "POST"])
def submit():
    success = False

    if request.method == "POST":
        student_name = request.form["student_name"]
        student_id = request.form["student_id"]
        category = request.form["category"]
        description = request.form["description"]

        conn = get_db_connection()
        conn.execute("""
            INSERT INTO complaints
            (student_name, student_id, category, description)
            VALUES (?, ?, ?, ?)
        """, (student_name, student_id, category, description))

        conn.commit()
        conn.close()

        success = True

    return render_template("submit.html", success=success)


@app.route("/admin")
def admin():
    conn = get_db_connection()
    complaints = conn.execute(
        "SELECT * FROM complaints ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return render_template("admin.html", complaints=complaints)


@app.route("/update/<int:complaint_id>", methods=["POST"])
def update_complaint(complaint_id):
    status = request.form["status"]
    remarks = request.form.get("remarks", "").strip()

    allowed_statuses = ["Pending", "In Progress", "Resolved"]

    if status not in allowed_statuses:
        return "Invalid status", 400

    conn = get_db_connection()
    conn.execute("""
        UPDATE complaints
        SET status = ?, remarks = ?
        WHERE id = ?
    """, (status, remarks, complaint_id))

    conn.commit()
    conn.close()

    return redirect(url_for("admin"))


@app.route("/track", methods=["GET", "POST"])
def track():
    complaints = []
    searched = False

    if request.method == "POST":
        student_id = request.form["student_id"].strip()

        conn = get_db_connection()
        complaints = conn.execute(
            "SELECT * FROM complaints WHERE student_id = ? ORDER BY id DESC",
            (student_id,)
        ).fetchall()
        conn.close()

        searched = True

    return render_template(
        "track.html",
        complaints=complaints,
        searched=searched
    )

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
