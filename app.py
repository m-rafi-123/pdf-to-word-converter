from flask import Flask, request, send_file, render_template
from pdf2docx import Converter
import os
import uuid

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'outputs'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["pdf_file"]
        if file and file.filename.endswith(".pdf"):
            file_id = str(uuid.uuid4())
            input_path = os.path.join(UPLOAD_FOLDER, f"{file_id}.pdf")
            output_path = os.path.join(OUTPUT_FOLDER, f"{file_id}.docx")
            file.save(input_path)

            cv = Converter(input_path)
            cv.convert(output_path, start=0, end=None)
            cv.close()

            return send_file(output_path, as_attachment=True)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
