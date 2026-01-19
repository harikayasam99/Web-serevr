from flask import Flask, render_template, request, redirect, url_for, flash
import json
from werkzeug.utils import secure_filename
import os

from analyzer import analyze_log_file

app = Flask(__name__)
app.secret_key = "supersecretkey"

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"log"}
MAX_FILE_SIZE = 2 * 1024 * 1024  # 2 MB

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_FILE_SIZE


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    if "logfile" not in request.files:
        flash("No file part found")
        return redirect(url_for("index"))

    file = request.files["logfile"]

    if file.filename == "":
        flash("No file selected")
        return redirect(url_for("index"))

    if not allowed_file(file.filename):
        flash("Only .log files are allowed")
        return redirect(url_for("index"))

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    # 🔥 Analyze log file
    results = analyze_log_file(filepath)

    # 🔥 THIS WAS MISSING (CRITICAL)
    chart_data = {
        "labels": list(map(str, results["status_counts"].keys())),
        "values": list(results["status_counts"].values())
    }

    return render_template(
        "results.html",
        results=results,
        filename=filename,
        chart_data=json.dumps(chart_data)
    )


if __name__ == "__main__":
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    app.run(debug=True)
