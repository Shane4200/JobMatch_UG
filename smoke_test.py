"""Headless smoke test: exercises every module the dashboard uses."""
import ast
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent

# 1. Syntax check of the app
with open(BASE / "app.py", encoding="utf-8") as f:
    ast.parse(f.read())
print("[ok] app.py parses")

# 2. Core imports
from src.data_loader import load_jobs
from src.cv_parser import parse_txt
from src.matcher import match_cv, aggregate_gaps
from src.recommender import build_learning_path
from src.scamguard import score_advert, ml_explain
from src.skills import extract_skills
from src.config import SCAM_MODEL, match_band, scam_band
import joblib

jobs = load_jobs()
print(f"[ok] loaded {len(jobs)} jobs")

# 3. CV parsing (txt path)
cv_text = parse_txt(("Curriculum Vitae\nSkills: Python, SQL, Git, Excel, communication.\n"
                      "I built Django and Flask apps and did data analysis with pandas.").encode())
assert "python" in extract_skills(cv_text)
print("[ok] parsed CV and detected skills")

# 4. Matching
results = match_cv(cv_text, jobs, top_n=5)
assert results, "no matches"
assert results[0].score >= results[-1].score
print(f"[ok] top match {results[0].score}% - {results[0].job_title}")

# 5. Gaps + learning path
gaps = aggregate_gaps(results)
path = build_learning_path([g[0] for g in gaps[:5]])
print(f"[ok] gaps={len(gaps)} learning-path={len(path)}")

# 6. ScamGuard
model = joblib.load(SCAM_MODEL) if SCAM_MODEL.exists() else None
assert model is not None, "scam model missing - run train.py"
scam = score_advert("URGENT! Pay registration fee via mobile money 0771234567. Limited slots!", model)
legit = score_advert("Junior Software Developer. Build Python and Django apps. Send CV to hr@company.co.ug.", model)
assert scam.score > legit.score, "scam should outscore legit"
print(f"[ok] scam={scam.score} ({scam.label}) vs legit={legit.score} ({legit.label})")
assert ml_explain(model, "pay registration fee urgent mobile money")
print("[ok] ML explanations generated")

print("\nSMOKE TEST PASSED")
