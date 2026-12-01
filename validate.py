"""Validate JobMatch UG datasets and models against expected schema.

Run: py validate.py
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
JOBS = ROOT / "src" / "data" / "ug_jobs.csv"
SCAM = ROOT / "src" / "data" / "scam_jobs.csv"
MODEL = ROOT / "src" / "models" / "scam_classifier.joblib"

errors = []


def check_jobs():
    if not JOBS.exists():
        errors.append("Missing src/data/ug_jobs.csv")
        return
    with open(JOBS, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"job_id", "job_title", "company", "location", "description", "requirements", "skills_required", "employment_type", "source"}
        if reader.fieldnames is None or not required.issubset(set(reader.fieldnames)):
            errors.append(f"ug_jobs.csv headers missing fields. Found: {reader.fieldnames}")
            return
        rows = list(reader)
    if len(rows) < 20:
        errors.append(f"ug_jobs.csv too small ({len(rows)} rows) - recommend >= 25")
    types = set(r.get("employment_type", "") for r in rows)
    for t in ["Internship", "Training", "Full-time"]:
        if t not in types:
            errors.append(f"ug_jobs.csv missing employment type: {t}")
    print(f"[OK] ug_jobs.csv: {len(rows)} rows, types={types}")


def check_scam():
    if not SCAM.exists():
        errors.append("Missing src/data/scam_jobs.csv")
        return
    with open(SCAM, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"text", "label"}
        if reader.fieldnames is None or not required.issubset(set(reader.fieldnames)):
            errors.append(f"scam_jobs.csv headers missing. Found: {reader.fieldnames}")
            return
        rows = list(reader)
    labels = set(r.get("label") for r in rows)
    if "0" not in labels or "1" not in labels:
        errors.append("scam_jobs.csv must contain both label 0 and 1")
    print(f"[OK] scam_jobs.csv: {len(rows)} rows, labels={labels}")


def check_model():
    if not MODEL.exists():
        errors.append("Missing src/models/scam_classifier.joblib - run: py train.py")
        return
    try:
        import joblib
        m = joblib.load(MODEL)
        print(f"[OK] scam_classifier.joblib loaded: {type(m).__name__}")
    except Exception as e:
        errors.append(f"Failed to load scam model: {e}")


if __name__ == "__main__":
    check_jobs()
    check_scam()
    check_model()
    if errors:
        print("\nVALIDATION ERRORS:")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print("\nALL CHECKS PASSED")
