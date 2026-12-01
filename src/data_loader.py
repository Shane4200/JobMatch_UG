"""Data loading helpers for JobMatch UG."""

import pandas as pd

from src.config import JOBS_CSV, SCAM_CSV
from src.skills import extract_skills


REQUIRED_COLUMNS = [
    "job_id", "job_title", "company", "location",
    "description", "requirements", "skills_required",
]


def load_jobs(path=JOBS_CSV) -> pd.DataFrame:
    """Load the curated Ugandan job advert dataset."""
    df = pd.read_csv(path)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Job dataset missing columns: {missing}")

    df = df.fillna("")
    for col in ("description", "requirements", "skills_required"):
        df[col] = df[col].astype(str)
    return df


def job_full_text(row) -> str:
    return " ".join([str(row.get("job_title", "")), str(row.get("description", "")), str(row.get("requirements", ""))])


def job_skills(row) -> set:
    declared = row.get("skills_required", "")
    raw = str(declared).replace(",", ";")
    skills = {s.strip().lower() for s in raw.split(";") if s.strip()}
    inferred = extract_skills(job_full_text(row))
    return skills | inferred


def load_scam_data(path=SCAM_CSV) -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df.fillna("")
    return df
