# PillPal

PillPal is a medication interaction checker that helps users identify possible drug conflicts. It can extract a drug name from a medicine label image or accept manual input, then compare that drug against a user-provided current medication list.

The app uses OCR, fuzzy matching, and a conflict database to detect interactions and present warnings.

## Summary

PillPal is a home medication interaction checker designed for rapid screening of prescription and over-the-counter drug combinations. Users can upload a medicine package photo or enter a drug name manually. The system performs OCR text extraction, maps the result to a known drug list, and evaluates potential interactions with the user's current medication list.

## Key Features

- Image upload interface with camera or file selection support
- Manual drug name entry fallback when OCR is unavailable or uncertain
- Comma-separated current medication input for quick review
- Bidirectional drug interaction detection using a built-in conflict database
- Persistent browser storage for current medication history
- Clear presentation of detected drug, interaction warnings, and disclaimer

## Repository Structure

```text
pillpal/
├── app.py                 # Flask application entry point
├── requirements.txt       # Python package dependencies
├── README.md              # Project documentation
├── static/
│   └── index.html         # Frontend user interface
├── uploads/               # Temporary image storage
└── utils/
    ├── ocr.py             # OCR extraction and text normalization
    ├── drug_matcher.py    # Drug name matching and fuzzy lookup
    └── conflict_engine.py # Medication interaction logic
```

## Installation

### 1. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 2. Install Tesseract OCR Engine

PillPal relies on the Tesseract OCR engine for image-to-text extraction.

#### Windows

1. Download and install the Tesseract binary from https://github.com/tesseract-ocr/tesseract.
2. Note the installation folder, for example `C:\Program Files\Tesseract-OCR`.
3. Add the Tesseract install path to your system `PATH`:

```powershell
setx PATH "%PATH%;C:\Program Files\Tesseract-OCR"
```

#### macOS

```bash
brew install tesseract
```

#### Linux

```bash
sudo apt update
sudo apt install tesseract-ocr
```

## Running the Application

Start the Flask server locally:

```bash
python app.py
```

Open the application in your browser at:

```text
http://127.0.0.1:5000
```

## Testing

Run the included conflict detection test suite:

```bash
pytest tests/test_conflict.py
```

## Usage Workflow

1. Enter your current medications in the provided input field.
2. Upload a photo of the medicine label or type the target drug name manually.
3. Review the detected drug, interaction status, and guidance message.
4. Use the disclaimer as a reminder that this tool is not a substitute for professional medical advice.

## Notes

- Uploaded images are stored temporarily in the `uploads/` folder.
- The current medication list is saved locally in the browser via `localStorage`.
- This application is intended for screening support only. Always consult a healthcare provider before changing medications.

## License

This project is distributed under the MIT License. See `LICENSE` for details.
