from flask import Flask, render_template, request, send_file
from pdf2docx import Converter
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'converted'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert_file():
    if 'pdf_file' not in request.files:
        return "No file uploaded", 400

    pdf_file = request.files['pdf_file']
    if pdf_file.filename == '':
        return "No selected file", 400

    pdf_path = os.path.join(UPLOAD_FOLDER, pdf_file.filename)
    docx_path = os.path.join(OUTPUT_FOLDER, os.path.splitext(pdf_file.filename)[0] + '.docx')
    pdf_file.save(pdf_path)

    try:
        converter = Converter(pdf_path)
        converter.convert(docx_path)
        converter.close()
    except Exception as e:
        return f"Error: {e}", 500

    return send_file(docx_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
