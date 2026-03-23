from flask import Flask, render_template, request, redirect, session, jsonify, url_for
import hashlib

app = Flask(__name__)
app.secret_key = "secret123"

users = {
    "student1": {"password": "pass1", "id": 1},
    "student2": {"password": "pass2", "id": 2},
    "student3": {"password": "pass3", "id": 3}
}

students = {
    1: {"name": "Alice", "marks": 85, "department": "CS"},
    2: {"name": "Bob", "marks": 90, "department": "IT"},
    3: {"name": "Charlie", "marks": 78, "department": "ECE"},
    -1: {"name": "Admin", "flag": "PEPxCyber{1d0r_expl0it3d"}
}

# helper: md5 hash of id
def hash_id(student_id):
    return hashlib.md5(str(student_id).encode()).hexdigest()

# reverse lookup (since md5 is one-way)
hash_map = {hash_id(i): i for i in students.keys()}

@app.route("/")
def home():
    return redirect("/login")

# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username]["password"] == password:
            session["user"] = username
            session["id"] = users[username]["id"]

            hashed = hash_id(session["id"])
            return redirect(f"/dashboard/{hashed}")

        return "Invalid credentials"

    return render_template("login.html")


# DASHBOARD (GET with MD5 ID)
@app.route("/dashboard/<user_hash>")
def dashboard(user_hash):
    if "user" not in session:
        return redirect("/login")

    if user_hash not in hash_map:
        return "Invalid link", 404

    student_id = hash_map[user_hash]
    data = students.get(student_id)

    # Admin page
    if student_id == -1:
        return render_template("admin.html", data=data)

    # normal student page
    return render_template(
        "dashboard.html",
        user=session["user"],
        student=data,
        hash=user_hash
    )


if __name__ == "__main__":
    app.run(debug=True)
