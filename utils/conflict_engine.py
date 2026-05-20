from typing import List, Tuple


drug_conflicts = {
    # Anticoagulants / Antiplatelets
    "Warfarin": [
        ("Aspirin", "⚠️ Severe: Significantly increased bleeding risk (GI or intracranial)"),
        ("Ibuprofen", "⚠️ Severe: Increased GI bleeding risk, reduces Warfarin metabolism"),
        ("Vitamin K", "🔴 Antagonist: Reduces Warfarin efficacy, may cause thrombosis"),
        ("Amoxicillin", "⚠️ Moderate: May enhance Warfarin effect, monitor INR"),
        ("Simvastatin", "⚠️ Moderate: Increased muscle damage and bleeding risk"),
    ],
    "Aspirin": [
        ("Warfarin", "⚠️ Severe: Significantly increased bleeding risk"),
        ("Ibuprofen", "⚠️ Moderate: Increased GI bleeding, reduces cardioprotective effect of Aspirin"),
        ("Naproxen", "⚠️ Moderate: Similar to Ibuprofen, increased bleeding risk"),
        ("Lisinopril", "⚠️ Low: May reduce blood pressure lowering effect"),
        ("Methotrexate", "⚠️ Severe: Increased Methotrexate toxicity"),
    ],
    # NSAIDs
    "Ibuprofen": [
        ("Warfarin", "⚠️ Severe: Increased bleeding risk"),
        ("Aspirin", "⚠️ Moderate: Reduces antiplatelet effect of Aspirin"),
        ("Lisinopril", "⚠️ Moderate: Reduces antihypertensive effect, increases kidney injury risk"),
        ("Furosemide", "⚠️ Moderate: Reduces diuretic effect, may cause edema"),
        ("Methotrexate", "⚠️ Severe: Increased kidney toxicity"),
        ("Lithium", "⚠️ Severe: Raises lithium levels, causing toxicity"),
    ],
    "Naproxen": [
        ("Warfarin", "⚠️ Moderate: Increased bleeding risk"),
        ("Lisinopril", "⚠️ Moderate: Reduces antihypertensive effect"),
        ("Furosemide", "⚠️ Low: Reduces diuretic effect"),
    ],
    # ACE inhibitors / ARBs
    "Lisinopril": [
        ("Ibuprofen", "⚠️ Moderate: Reduces antihypertensive effect, increases kidney injury risk"),
        ("Spironolactone", "⚠️ Severe: Increased hyperkalemia risk (may cause arrhythmia)"),
        ("Candesartan", "🔄 Redundant: Combined use may cause excessive hypotension and kidney injury"),
        ("Furosemide", "⚠️ Moderate: Excessive hypotension risk"),
        ("Lithium", "⚠️ Severe: Raises lithium levels, causing toxicity"),
    ],
    "Candesartan": [
        ("Spironolactone", "⚠️ Severe: Increased hyperkalemia risk"),
        ("Ibuprofen", "⚠️ Moderate: Reduces antihypertensive effect"),
        ("Lisinopril", "🔄 Redundant: Combined use risk outweighs benefit"),
    ],
    # Diuretics
    "Furosemide": [
        ("Ibuprofen", "⚠️ Moderate: Reduces diuretic effect, may cause edema"),
        ("Lisinopril", "⚠️ Moderate: Excessive hypotension, monitor on first use"),
        ("Digoxin", "⚠️ Severe: Increased Digoxin toxicity (arrhythmia)"),
        ("Metronidazole", "⚠️ Low: May increase side effects"),
    ],
    "Spironolactone": [
        ("Lisinopril", "⚠️ Severe: Hyperkalemia risk"),
        ("Candesartan", "⚠️ Severe: Hyperkalemia risk"),
        ("Ibuprofen", "⚠️ Moderate: Reduces efficacy"),
        ("Digoxin", "⚠️ Moderate: May increase Digoxin levels"),
        ("Potassium Chloride", "🔴 Contraindicated: Severe hyperkalemia risk, do not combine"),
    ],
    "Hydrochlorothiazide": [
        ("Digoxin", "⚠️ Moderate: Hypokalemia increases Digoxin toxicity"),
        ("Ibuprofen", "⚠️ Moderate: Reduces antihypertensive effect"),
        ("Lithium", "⚠️ Severe: Raises lithium levels, causing toxicity"),
    ],
    # Diabetes medications
    "Metformin": [
        ("Alcohol", "⚠️ Severe: Increased lactic acidosis risk, avoid alcohol"),
        ("Cimetidine", "⚠️ Moderate: Increases Metformin concentration"),
        ("Iodinated Contrast Media", "⚠️ Severe: Discontinue for 48 hours if kidney function normal, otherwise lactic acidosis risk"),
    ],
    "Glimepiride": [
        ("Alcohol", "⚠️ Severe: May cause hypoglycemic coma"),
        ("Aspirin", "⚠️ Moderate: Enhances glucose-lowering effect, increased hypoglycemia risk"),
    ],
    # Statins
    "Simvastatin": [
        ("Clarithromycin", "🔴 Contraindicated: Severe muscle damage or kidney failure"),
        ("Itraconazole", "🔴 Contraindicated: Severe muscle toxicity"),
        ("Cyclosporine", "🔴 Contraindicated: Severe muscle toxicity"),
        ("Gemfibrozil", "🔴 Contraindicated: Severe muscle toxicity"),
        ("Warfarin", "⚠️ Moderate: Increased bleeding risk, monitor INR"),
        ("Amlodipine", "⚠️ Low: Increases Simvastatin levels, limit dose to ≤20mg"),
    ],
    "Atorvastatin": [
        ("Clarithromycin", "⚠️ Severe: Increased muscle injury risk"),
        ("Itraconazole", "⚠️ Severe: Increased muscle toxicity"),
        ("Cyclosporine", "⚠️ Severe: Increased muscle toxicity"),
    ],
    # Cardiac drugs
    "Digoxin": [
        ("Furosemide", "⚠️ Severe: Hypokalemia increases Digoxin toxicity, causes arrhythmia"),
        ("Hydrochlorothiazide", "⚠️ Severe: Hypokalemia risk"),
        ("Spironolactone", "⚠️ Moderate: Increases Digoxin levels"),
        ("Clarithromycin", "⚠️ Severe: Raises Digoxin levels to toxic range"),
        ("Verapamil", "⚠️ Severe: Significantly increases Digoxin levels"),
    ],
    "Amiodarone": [
        ("Warfarin", "⚠️ Severe: Enhances anticoagulant effect, greatly increased bleeding risk"),
        ("Simvastatin", "⚠️ Severe: Increases muscle toxicity, limit dose"),
        ("Digoxin", "⚠️ Severe: Raises Digoxin levels to toxic range"),
    ],
    # Antibiotics
    "Clarithromycin": [
        ("Simvastatin", "🔴 Contraindicated: Severe muscle damage"),
        ("Atorvastatin", "⚠️ Severe: Increased muscle toxicity"),
        ("Digoxin", "⚠️ Severe: Raises Digoxin levels"),
        ("Warfarin", "⚠️ Moderate: Enhances anticoagulant effect"),
        ("Colchicine", "🔴 Contraindicated: Can be fatal"),
    ],
    "Amoxicillin": [
        ("Warfarin", "⚠️ Moderate: Enhances anticoagulant effect"),
        ("Methotrexate", "⚠️ Moderate: Reduces excretion of Methotrexate, increases toxicity"),
    ],
    "Metronidazole": [
        ("Alcohol", "🔴 Contraindicated: Disulfiram-like reaction (severe nausea, hypotension, dyspnea)"),
        ("Warfarin", "⚠️ Severe: Significantly enhances anticoagulant effect, greatly increased bleeding risk"),
    ],
    # Other common drugs and substances
    "Alcohol": [
        ("Metformin", "⚠️ Severe: Increased lactic acidosis risk"),
        ("Glimepiride", "⚠️ Severe: May cause hypoglycemic coma"),
        ("Metronidazole", "🔴 Contraindicated: Disulfiram-like reaction"),
        ("Acetaminophen", "⚠️ Severe: Increased liver toxicity"),
        ("Warfarin", "⚠️ Low: Short-term low amount minimal effect, heavy use increases bleeding risk"),
        ("Ibuprofen", "⚠️ Moderate: Increased stomach bleeding risk"),
    ],
    "Methotrexate": [
        ("Ibuprofen", "⚠️ Severe: Increased kidney toxicity and bone marrow suppression"),
        ("Aspirin", "⚠️ Severe: Same as above"),
        ("Amoxicillin", "⚠️ Moderate: Reduces excretion, increases toxicity"),
    ],
    "Lithium": [
        ("Ibuprofen", "⚠️ Severe: Raises lithium levels to toxic range"),
        ("Lisinopril", "⚠️ Severe: Raises lithium levels, causing toxicity"),
        ("Hydrochlorothiazide", "⚠️ Severe: Raises lithium levels"),
        ("Furosemide", "⚠️ Moderate: May raise lithium levels"),
    ],
    "Cyclosporine": [
        ("Ibuprofen", "⚠️ Severe: Increased kidney toxicity"),
        ("Simvastatin", "🔴 Contraindicated: Severe muscle toxicity"),
        ("Clarithromycin", "⚠️ Severe: Increases Cyclosporine levels, increased kidney toxicity"),
    ],
    "Colchicine": [
        ("Clarithromycin", "🔴 Contraindicated: Can be fatal"),
        ("Simvastatin", "⚠️ Severe: Increased muscle toxicity"),
    ],
}


def normalize_drug_name(drug_name: str) -> str:
    if not drug_name:
        return ""
    return drug_name.strip().title()


def _find_conflict(source: str, targets: List[str]) -> List[Tuple[str, str]]:
    warnings = []
    if source in drug_conflicts:
        for other_drug, message in drug_conflicts[source]:
            if other_drug.title() in [target.title() for target in targets]:
                warnings.append((other_drug.title(), message))
    return warnings


def check_conflicts(new_drug: str, current_drugs: List[str]) -> (bool, str):
    """Check both directions for drug interactions and return status plus detail."""
    normalized_current = [normalize_drug_name(drug) for drug in current_drugs if drug]
    normalized_new = normalize_drug_name(new_drug)
    warnings = []

    if normalized_new and normalized_new != "Unknown":
        warnings.extend(_find_conflict(normalized_new, normalized_current))

    for current_drug in normalized_current:
        warnings.extend(_find_conflict(current_drug, [normalized_new]))

    if not warnings:
        return False, "No known conflicts detected."

    unique_messages = []
    seen = set()
    for drug, text in warnings:
        if text not in seen:
            unique_messages.append(text)
            seen.add(text)

    return True, " | ".join(unique_messages)
