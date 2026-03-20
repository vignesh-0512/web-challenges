from flask import Flask, render_template, request
import os

app = Flask(__name__)

BASE_DIR = "documents"

@app.route("/")
def dashboard():
    structure = {
        "Reports": os.listdir("documents/reports"),
        "Logs": os.listdir("documents/logs"),
        "Docs": os.listdir("documents/docs"),
    }
    return render_template("dashboard.html", structure=structure)

@app.route("/open")
def open_file():
    file = request.args.get("file")

    if not file:
        return "No file selected"

    filepath = os.path.join(BASE_DIR, file)

    try:
        with open(filepath, "r") as f:
            content = f.read()
    except:
        content = "Unable to read file"

    # ✅ Add structure again
    structure = {
        "Reports": os.listdir("documents/reports"),
        "Logs": os.listdir("documents/logs"),
        "Docs": os.listdir("documents/docs"),
    }

    return render_template(
        "dashboard.html",
        content=content,
        current=file,
        structure=structure   # 🔥 THIS WAS MISSING
    )
if __name__ == "__main__":
    app.run(debug=True)