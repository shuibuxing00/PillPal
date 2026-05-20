from flask import Flask, jsonify, request
from werkzeug.utils import secure_filename
from pathlib import Path

from utils.ocr import extract_drug_from_image
from utils.drug_matcher import normalize_drug_name, match_drug_name
from utils.conflict_engine import check_conflicts

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_FOLDER = BASE_DIR / "uploads"
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "bmp", "gif"}

app = Flask(__name__, static_folder="static", static_url_path="")
app.config["UPLOAD_FOLDER"] = str(UPLOAD_FOLDER)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5 MB

DISCLAIMER = (
    "This tool is for screening purposes only and does not replace professional medical advice."
)


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def index():
    return app.send_static_file("index.html")


@app.route("/upload", methods=["POST"])
def upload_image():
    if "image" not in request.files:
        return jsonify({"error": "No image file part."}), 400

    image_file = request.files["image"]
    if image_file.filename == "":
        return jsonify({"error": "No selected file."}), 400

    if not allowed_file(image_file.filename):
        return jsonify({"error": "Unsupported file type."}), 400

    filename = secure_filename(image_file.filename)
    target_path = UPLOAD_FOLDER / filename
    image_file.save(target_path)

    raw_text = extract_drug_from_image(str(target_path))
    detected_drug = match_drug_name(raw_text)
    current_drugs = request.form.get("current_drugs", "")
    current_drug_list = [normalize_drug_name(item) for item in current_drugs.split(",") if item.strip()]

    conflict_found, conflict_details = check_conflicts(detected_drug, current_drug_list)
    response = {
        "detected_drug": detected_drug,
        "raw_text": raw_text,
        "current_drugs": current_drug_list,
        "conflict_found": conflict_found,
        "conflict_details": conflict_details,
        "disclaimer": DISCLAIMER,
    }
    return jsonify(response)


@app.route("/check", methods=["POST"])
def check_drug():
    input_drug = request.form.get("manual_drug", "").strip()
    current_drugs = request.form.get("current_drugs", "")
    current_drug_list = [normalize_drug_name(item) for item in current_drugs.split(",") if item.strip()]

    if not input_drug:
        return jsonify({"error": "No drug name provided."}), 400

    detected_drug = match_drug_name(input_drug)
    conflict_found, conflict_details = check_conflicts(detected_drug, current_drug_list)
    response = {
        "detected_drug": detected_drug,
        "raw_text": input_drug,
        "current_drugs": current_drug_list,
        "conflict_found": conflict_found,
        "conflict_details": conflict_details,
        "disclaimer": DISCLAIMER,
    }
    return jsonify(response)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
