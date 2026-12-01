"""Regression checks for CR-01 and CR-02 (1 Dec 2026)."""

import ast
from pathlib import Path

from src.config import scam_band
from src.cv_parser import parse_cv
from src.data_loader import load_jobs
from src.matcher import match_cv
from src.scamguard import score_advert
import joblib

BASE = Path(__file__).resolve().parent
MODEL_PATH = BASE / "src" / "models" / "scam_classifier.joblib"

# CR-01: friendly error for empty CV upload, and normal TXT parsing still works.
try:
    parse_cv("empty.txt", b"")
    raise AssertionError("empty upload did not raise")
except ValueError as exc:
    assert "empty" in str(exc).lower(), str(exc)
    print("[ok] CR-01 empty upload gives friendly error")

cv_text = parse_cv("sample.txt", "Skills: Python, SQL, Git.".encode())
assert "python" in cv_text.lower()
print("[ok] CR-01 TXT parsing still works")

# CR-02: UI now explains risk bands at the point of interpretation.
app_source = (BASE / "app.py").read_text(encoding="utf-8")
ast.parse(app_source)
assert "Risk bands: Low = 0–39%" in app_source
print("[ok] CR-02 risk-band caption present and app.py parses")

# Existing functionality: matching and ScamGuard still work.
jobs = load_jobs()
results = match_cv(cv_text, jobs, top_n=3)
assert results and results[0].score >= results[-1].score
print(f"[ok] matching still works: top={results[0].score:.1f}%")

model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None
assert model is not None
scam = score_advert("URGENT! Pay registration fee via mobile money. Limited slots!", model)
legit = score_advert("Junior Developer. Send CV to hr@example.co.ug. No fee.", model)
assert scam.score > legit.score
print(f"[ok] ScamGuard still works: scam={scam.score:.1f} vs legit={legit.score:.1f}")

assert scam_band(69.4)[0] == "Medium Risk"
assert scam_band(75.0)[0] == "High Risk"
print("[ok] risk-band thresholds consistent")

print("\nREGRESSION TEST PASSED")
