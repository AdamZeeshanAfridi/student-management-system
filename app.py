
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = [
    {"id": 1, "name": "Adam", "course": "Software Engineering"},
    {"id": 2, "name": "Ali", "course": "Computer Science"},
    {"id": 3, "name": "Sara", "course": "Artificial Intelligence"}
]

@app.route("/")
def home():
    return render_template("index.html", students=students)

@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name")
    course = request.form.get("course")

    if name and course:
        students.append({
            "id": len(students) + 1,
            "name": name,
            "course": course
        })

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)