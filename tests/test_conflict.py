from utils.conflict_engine import check_conflicts


def test_conflict_detects_warfarin_aspirin():
    found, details = check_conflicts("Warfarin", ["Aspirin"])
    assert found is True
    assert "Significantly increased bleeding risk" in details


def test_conflict_detects_aspirin_warfarin():
    found, details = check_conflicts("Aspirin", ["Warfarin"])
    assert found is True
    assert "Significantly increased bleeding risk" in details


def test_no_conflict_for_unrelated_drugs():
    found, details = check_conflicts("Metformin", ["Aspirin"])
    assert found is False
    assert "No known conflicts detected" in details


def test_unknown_drug_returns_no_conflict():
    found, details = check_conflicts("UnknownDrug", ["Aspirin"])
    assert found is False
    assert "No known conflicts detected" in details
