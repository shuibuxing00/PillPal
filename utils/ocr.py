import pytesseract
from PIL import Image
import re

from .drug_matcher import match_drug_name


def extract_drug_from_image(image_path: str) -> str:
    """Extract possible drug text from an image using Tesseract OCR."""
    try:
        image = Image.open(image_path)
    except Exception:
        return ""

    raw_text = pytesseract.image_to_string(image, lang="eng")
    normalized = _clean_text(raw_text)
    if not normalized:
        return ""

    matched = match_drug_name(normalized)
    return matched


def _clean_text(text: str) -> str:
    if not text:
        return ""
    cleaned = text.strip().replace('\n', ' ').replace('\r', ' ')
    cleaned = re.sub(r'[^A-Za-z0-9 ,\-]', ' ', cleaned)
    cleaned = re.sub(r'\s+', ' ', cleaned)
    return cleaned
