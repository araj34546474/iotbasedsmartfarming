from flask import Flask, request, render_template, jsonify
import cv2
import numpy as np
import pytesseract
import piexif
from PIL import Image
import os11

# Initialize Flask app
app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)  # Create folder if not exists
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Function to extract metadata (EXIF)
def extract_metadata(image_path):
    """Extract metadata from an image."""
    img = Image.open(image_path)
    exif_data = img.info.get("exif")
    return piexif.load(exif_data) if exif_data else "No metadata found."

# Function to extract hidden messages (LSB Steganography)
def extract_message(image_path):
    """Extract a hidden binary message from an image."""
    img = Image.open(image_path)
    img_array = np.array(img).flatten()

    binary_message = "".join(str(pixel & 1) for pixel in img_array)
    message_bytes = [binary_message[i:i+8] for i in range(0, len(binary_message), 8)]
    message = ''.join(chr(int(byte, 2)) for byte in message_bytes if 32 <= int(byte, 2) <= 126)

    return message if message else "No hidden message detected."

# Function to extract visible/invisible text using OCR
def extract_text_from_image(image_path):
    """Extract text from an image using OCR."""
    img = Image.open(image_path)
    extracted_text = pytesseract.image_to_string(img)
    return extracted_text.strip() if extracted_text.strip() else "No visible text detected."

# Function to detect QR codes in an image
def detect_qr_code(image_path):
    """Detect QR codes in an image."""
    img = cv2.imread(image_path)
    if img is None:
        return "Image not found or invalid format."

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  
    detector = cv2.QRCodeDetector()
    data, _, _ = detector.detectAndDecode(gray)

    return data if data else "No QR code found."

# Route to upload and analyze an image
@app.route("/", methods=["GET", "POST"])
def upload_file():
    if request.method == "POST":
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded"})
        
        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "No selected file"})

        # Save the uploaded file
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        # Process image
        result = {
            "metadata": extract_metadata(filepath),
            "hidden_message": extract_message(filepath),
            "ocr_text": extract_text_from_image(filepath),
            "qr_code": detect_qr_code(filepath)
        }

        # Delete file after processing
        os.remove(filepath)  

        return jsonify(result)

    return render_template("index.html")

# Run Flask App
if __name__ == "__main__":
    app.run(debug=True)
