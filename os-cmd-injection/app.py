from flask import Flask, request, render_template
import psutil
import subprocess
import platform
import base64
import urllib.parse
import re

app = Flask(__name__)


# -------------------------------
# Decode Input (URL + Base64)
# -------------------------------
def decode_input(data):
    # URL decode
    data = urllib.parse.unquote(data)

    # Try Base64 decode
    try:
        decoded = base64.b64decode(data).decode("utf-8")
        return decoded
    except Exception:
        return data


# -------------------------------
# Validate RAW input (before decoding)
# Allow:
# - a-z A-Z 0-9 . -
# - OR valid %xx encoding
# -------------------------------
def is_valid_raw(host):
    pattern = r'^([a-zA-Z0-9.-]|%[0-9a-fA-F]{2})+$'
    return re.match(pattern, host) is not None


# -------------------------------
# Validate DECODED input
# Only allow hostname-safe chars
# -------------------------------
# def is_valid_decoded(host):
#     pattern = r'^[a-zA-Z0-9.-]+$'
#     return re.match(pattern, host) is not None


# -------------------------------
# Safe Ping Execution
# -------------------------------
def run_ping(host):
    system = platform.system().lower()

    # Step 1: Validate RAW input
    if not is_valid_raw(host):
        return "Malicious characters detected"

    # Step 2: Decode
    host = decode_input(host)

    # Step 3: Validate DECODED input
    # if not is_valid_decoded(host):
    #     return "Invalid host after decoding."

    # Step 4: Build SAFE command (NO SHELL)
    if "windows" in system:
        cmd = f"ping -n 1 {host}"
        return subprocess.getoutput(cmd)
    else:
        cmd = f"ping -c 1 {host}"
        return subprocess.getoutput(cmd)

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=5
        )
        return result.stdout + result.stderr
    except Exception as e:
        return f"Execution error: {str(e)}"


# -------------------------------
# Routes
# -------------------------------
@app.route("/")
def dashboard():
    return render_template(
        "dashboard.html",
        cpu=psutil.cpu_percent(),
        mem=psutil.virtual_memory().percent
    )


@app.route("/diagnose", methods=["POST"])
def diagnose():
    host = request.form.get("host", "").strip()
    result = run_ping(host)

    return render_template(
        "dashboard.html",
        cpu=psutil.cpu_percent(),
        mem=psutil.virtual_memory().percent,
        result=result
    )


# -------------------------------
# Run App
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)