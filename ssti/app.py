from flask import Flask, render_template, request, render_template_string

app = Flask(__name__)

# 🏠 Home
@app.route("/")
def home():
    return render_template("index.html")

# 📄 About
@app.route("/about")
def about():
    return render_template("about.html")

# 💼 Careers Page
@app.route("/careers", methods=["GET", "POST"])
def careers():
    if request.method == "POST":
        name = request.form.get("name")
        cover_letter = request.form.get("cover_letter")

        # Redirect to preview

        return render_template_string(f"""
<!DOCTYPE html>
<html>
<head>
    <title>Application Preview</title>
    <style>
        body {{
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(to right, #eef2ff, #f8fafc);
            margin: 0;
            padding: 0;
        }}

        .container {{
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }}

        .card {{
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
            width: 500px;
            animation: fadeIn 0.4s ease-in-out;
        }}

        h2 {{
            margin-top: 0;
            color: #1e293b;
        }}

        .label {{
            font-weight: 600;
            margin-top: 15px;
        }}

        .box {{
            background: #f1f5f9;
            padding: 12px;
            border-radius: 8px;
            margin-top: 5px;
        }}

        .buttons {{
            margin-top: 20px;
            display: flex;
            gap: 10px;
        }}

        button {{
            padding: 10px 18px;
            border: none;
            border-radius: 6px;
            cursor: pointer;
            font-weight: 500;
        }}

        .back {{
            background: #64748b;
            color: white;
        }}

        .submit {{
            background: #22c55e;
            color: white;
        }}

        button:hover {{
            opacity: 0.9;
        }}

        @keyframes fadeIn {{
            from {{
                opacity: 0;
                transform: translateY(10px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}
    </style>
</head>

<body>

<div class="container">
    <div class="card">
        <h2>Application Preview</h2>

        <div class="label">Name</div>
        <div class="box">{name}</div>

        <div class="label">Cover Letter</div>
        <div class="box">{cover_letter}</div>

        <div class="buttons">
            <a href="/careers">
                <button class="back">⬅ Go Back</button>
            </a>
            <button class="submit">Submit</button>
        </div>
    </div>
</div>

</body>
</html>
""")
    return render_template("careers.html")

if __name__ == "__main__":
    app.run(debug=True)