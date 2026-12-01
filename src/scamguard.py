"""Job ScamGuard UG: hybrid rule-based + ML scam detection with explanations."""

import re
from dataclasses import dataclass, field

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from src.config import SCAM_ADVICE, SCAM_PATTERNS


@dataclass
class ScamResult:
    score: float
    label: str
    colour: str
    flags: list = field(default_factory=list)
    advice: list = field(default_factory=list)
    ml_probability: float = 0.0
    rule_score: float = 0.0


def rule_flags(text: str):
    """Return list of (family, matched_phrase) red flags found in text."""
    lowered = text.lower()
    found = []
    for family, patterns in SCAM_PATTERNS.items():
        for pattern in patterns:
            m = re.search(pattern, lowered, re.IGNORECASE)
            if m:
                found.append((family, m.group(0).strip()))
                break
    return found


def build_scam_model(texts, labels):
    """Train a TF-IDF + logistic regression scam classifier."""
    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=5000)),
        ("clf", LogisticRegression(max_iter=1000, class_weight="balanced")),
    ])
    pipeline.fit(texts, labels)
    return pipeline


def ml_explain(model, text, top_k=8):
    """Return the tokens pushing the prediction toward the 'fake' class."""
    vectorizer = model.named_steps["tfidf"]
    clf = model.named_steps["clf"]
    vec = vectorizer.transform([text.lower()])
    feature_names = np.array(vectorizer.get_feature_names_out())
    coefs = clf.coef_[0]

    nonzero = vec.nonzero()[1]
    contributions = []
    for idx in nonzero:
        contributions.append((feature_names[idx], coefs[idx] * vec[0, idx]))
    contributions.sort(key=lambda c: c[1], reverse=True)
    # Keep only positive (fake-leaning) contributions
    return [(t, round(float(c), 3)) for t, c in contributions[:top_k] if c > 0]


def score_advert(text: str, model=None) -> ScamResult:
    from src.config import scam_band

    flags = rule_flags(text)
    rule_score = min(len(flags) * 25.0, 100.0)

    ml_prob = 0.0
    if model is not None:
        ml_prob = float(model.predict_proba([text])[0][1]) * 100

    # Blend: rules carry 60%, ML carries 40% when available.
    if model is not None:
        score = 0.6 * rule_score + 0.4 * ml_prob
    else:
        score = rule_score

    label, colour = scam_band(score)

    advice = []
    for family, _ in flags:
        tip = SCAM_ADVICE.get(family)
        if tip and tip not in advice:
            advice.append(tip)
    if not advice:
        advice.append("No common scam patterns detected, but always verify the employer through official channels before sharing personal information.")

    return ScamResult(
        score=round(score, 1),
        label=label,
        colour=colour,
        flags=[{"family": f, "phrase": p, "advice": SCAM_ADVICE.get(f, "")} for f, p in flags],
        advice=advice,
        ml_probability=round(ml_prob, 1),
        rule_score=round(rule_score, 1),
    )
