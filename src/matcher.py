"""Explainable CV-to-job matching engine.

Combines TF-IDF cosine similarity over job text with an explicit skill-set
overlap score, then explains the result with per-skill contribution and
high-demand gap ranking.
"""

from dataclasses import dataclass, field

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.config import HIGH_DEMAND_SKILLS
from src.data_loader import job_full_text, job_skills
from src.skills import extract_skills, skills_to_text


@dataclass
class MatchResult:
    job_id: str
    job_title: str
    company: str
    location: str
    score: float
    matched_skills: list = field(default_factory=list)
    missing_skills: list = field(default_factory=list)
    tfidf_score: float = 0.0
    skill_score: float = 0.0
    contributions: list = field(default_factory=list)


def _build_vectorizer(df):
    corpus = [
        skills_to_text(job_skills(row)) + " " + job_full_text(row)
        for _, row in df.iterrows()
    ]
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(corpus)
    return vectorizer, matrix


def match_cv(cv_text: str, df, top_n: int = 10) -> list:
    """Return a ranked list of MatchResult objects for the CV."""
    cv_skills = extract_skills(cv_text)
    cv_skill_text = skills_to_text(cv_skills)

    vectorizer, matrix = _build_vectorizer(df)
    cv_vector = vectorizer.transform([cv_skill_text + " " + cv_text.lower()])
    tfidf_scores = cosine_similarity(cv_vector, matrix).flatten()

    results = []
    for idx, (_, row) in enumerate(df.iterrows()):
        req_skills = job_skills(row)
        if not req_skills:
            continue

        matched = sorted(cv_skills & req_skills)
        missing = sorted(req_skills - cv_skills)
        skill_score = len(matched) / len(req_skills)

        tfidf = float(tfidf_scores[idx])
        # 60% explicit skill overlap, 40% textual similarity
        final = (0.6 * skill_score + 0.4 * tfidf) * 100

        contributions = _skill_contributions(req_skills, matched, missing)

        results.append(
            MatchResult(
                job_id=str(row.get("job_id", "")),
                job_title=str(row.get("job_title", "")),
                company=str(row.get("company", "")),
                location=str(row.get("location", "")),
                score=round(final, 1),
                matched_skills=matched,
                missing_skills=missing,
                tfidf_score=round(tfidf, 3),
                skill_score=round(skill_score, 3),
                contributions=contributions,
            )
        )

    results.sort(key=lambda r: r.score, reverse=True)
    return results[:top_n]


def _skill_contributions(req_skills, matched, missing):
    """Rank required skills by their weight toward the match score."""
    total = len(req_skills) or 1
    contribs = []
    for skill in matched:
        contribs.append({
            "skill": skill,
            "status": "matched",
            "weight": round(1 / total, 3),
            "reason": "Present in your CV",
        })
    for skill in missing:
        demand = skill in HIGH_DEMAND_SKILLS
        contribs.append({
            "skill": skill,
            "status": "missing",
            "weight": round(1 / total, 3),
            "reason": "High-demand skill" if demand else "Required by employer",
        })
    # Missing high-demand skills first, then matched
    contribs.sort(key=lambda c: (c["status"] == "matched", not (c["skill"] in HIGH_DEMAND_SKILLS)))
    return contribs


def aggregate_gaps(results) -> list:
    """Across the ranked jobs, count how often each skill is missing."""
    gap_counts = {}
    for r in results:
        for skill in r.missing_skills:
            gap_counts[skill] = gap_counts.get(skill, 0) + 1
    ranked = sorted(
        gap_counts.items(),
        key=lambda kv: (kv[1], kv[0] in HIGH_DEMAND_SKILLS),
        reverse=True,
    )
    return ranked
