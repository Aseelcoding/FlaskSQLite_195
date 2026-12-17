import os
import sqlite3
from flask import Flask, g, render_template, redirect, request, url_for, flash

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE = os.path.join(BASE_DIR, "instance", "campus.db")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


def init_db():
    db = get_db()
    with app.open_resource("schema.sql") as f:
        db.executescript(f.read().decode("utf8"))


@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()


@app.route("/")
def index():
    rows = get_db().execute(
        "SELECT * FROM students ORDER BY name"
    ).fetchall()
    return render_template("index.html", data=rows)


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        f = request.form
        student_no = f["student_no"].strip()
        name = f["name"].strip()
        major = f["major"].strip()

        if not student_no or not name or not major:
            flash("All fields are required.", "error")
            return render_template("form.html", student=f)

        try:
            db = get_db()
            db.execute(
                "INSERT INTO students (student_no, name, major) VALUES (?, ?, ?)",
                (student_no, name, major)
            )
            db.commit()
            flash("Student added successfully.", "success")
        except sqlite3.IntegrityError:
            flash("This student number already exists.", "error")
            return render_template("form.html", student=f)

        return redirect(url_for("index"))

    return render_template("form.html", student=None)


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    db = get_db()
    student = db.execute(
        "SELECT * FROM students WHERE id = ?", (id,)
    ).fetchone()

    if student is None:
        return "Student not found", 404

    if request.method == "POST":
        f = request.form
        db.execute(
            "UPDATE students SET name = ?, major = ? WHERE id = ?",
            (f["name"].strip(), f["major"].strip(), id)
        )
        db.commit()
        flash("Student updated successfully.", "success")
        return redirect(url_for("index"))

    return render_template("form.html", student=student)


@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    db = get_db()
    db.execute("DELETE FROM students WHERE id = ?", (id,))
    db.commit()
    flash("Student deleted successfully.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)
    with app.app_context():
        init_db()
    app.run(host="0.0.0.0", port=6001, debug=True)
