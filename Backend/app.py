from flask import Flask, request, jsonify
from flask_cors import CORS
from ocr import extract_text
from summarizer import summarize_text
from clause_detector import detect_clauses

app = Flask(__name__)
CORS(app)

@app.route("/process", methods=["POST"])
def process():
    file = request.files["file"]
    filename = file.filename
    file_path = f"temp_{filename}"
    file.save(file_path)


    # 1. OCR
    text = extract_text(file_path)

    # 2. Summarization
    summary = summarize_text(text)

    # 3. Clause Detection
    clauses = detect_clauses(text)

    return jsonify({
        "summary": summary,
        "clauses": clauses
    })

if __name__ == "__main__":
    app.run(debug=True)
