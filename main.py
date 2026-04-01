
from flask import Flask, request, jsonify
import fitz  # PyMuPDF
from PIL import Image
import pytesseract
import io

app = Flask(__name__)

def extract_text_from_pdf(pdf_bytes):
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def extract_text_from_image(image_bytes):
    image = Image.open(io.BytesIO(image_bytes))
    text = pytesseract.image_to_string(image)
    return text

@app.route('/extract-text', methods=['POST'])
def extract_text():
    file = request.files.get('file')
    if not file:
        return jsonify({"error": "No file provided"}), 400

    filename = file.filename.lower()
    file_bytes = file.read()

    try:
        if filename.endswith('.pdf'):
            text = extract_text_from_pdf(file_bytes)
        elif filename.endswith(('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif')):
            text = extract_text_from_image(file_bytes)
        else:
            return jsonify({"error": "Unsupported file format"}), 400
    except Exception as e:
        return jsonify({"error": f"Failed to extract text: {str(e)}"}), 422

    return jsonify({"text": text})

@app.route('/', methods=['GET'])
def status():
    return jsonify({"status": "working"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

