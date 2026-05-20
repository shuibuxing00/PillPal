from typing import List
from difflib import SequenceMatcher

try:
    from fuzzywuzzy import process
except ImportError:
    process = None

SUPPORTED_DRUGS = [
    "Warfarin",
    "Aspirin",
    "Ibuprofen",
    "Lisinopril",
    "Metformin",
    "Simvastatin",
    "Clarithromycin",
    "Alcohol",
    "Digoxin",
    "Furosemide",
    "Spironolactone",
    "Hydrochlorothiazide",
    "Candesartan",
    "Naproxen",
    "Amoxicillin",
    "Metronidazole",
    "Methotrexate",
    "Lithium",
    "Cyclosporine",
    "Colchicine",
    "Amiodarone",
    "Atorvastatin",
    "Glimepiride",
]


def normalize_drug_name(raw_name: str) -> str:
    """Normalize a drug name for lookup and matching."""
    if not raw_name:
        return ""
    normalized = raw_name.strip().lower()
    normalized = normalized.replace('  ', ' ')
    return normalized


def _score_match(name: str, candidate: str) -> float:
    return SequenceMatcher(None, name.lower(), candidate.lower()).ratio() * 100


def match_drug_name(raw_name: str) -> str:
    """Match raw text to the most likely supported drug name."""
    cleaned = normalize_drug_name(raw_name)
    if not cleaned:
        return "Unknown"

    # Direct contains check first
    for drug in SUPPORTED_DRUGS:
        if drug.lower() in cleaned or cleaned in drug.lower():
            return drug

    if process:
        match, score = process.extractOne(cleaned, SUPPORTED_DRUGS)
        if score and score >= 65:
            return match

    best_match = "Unknown"
    best_score = 0.0
    for drug in SUPPORTED_DRUGS:
        score = _score_match(cleaned, drug)
        if score > best_score:
            best_score = score
            best_match = drug

    return best_match if best_score >= 60 else "Unknown"
