"""Skill extraction and normalisation utilities."""

import re

from src.config import SKILLS

# Pre-compile a pattern per skill using word boundaries. Some skills contain
# regex-special characters (c++, c#, node.js) so we escape them first.
_SKILL_PATTERNS = []
for _skill in SKILLS:
    escaped = re.escape(_skill)
    # allow optional punctuation between tokens, e.g. "node.js" / "node js"
    pattern = re.sub(r"\\ ", r"[\\s\\-]*", escaped)
    _SKILL_PATTERNS.append((_skill, re.compile(rf"(?<!\w){pattern}(?!\w)", re.IGNORECASE)))

# A few natural-language aliases that map onto canonical skills.
ALIASES = {
    "ml": "machine learning",
    "ai": "machine learning",
    "js": "javascript",
    "ts": "typescript",
    "postgres": "postgresql",
    "power bi": "power bi",
    "ms excel": "excel",
    "ms word": "communication",
    "nodejs": "node.js",
    "golang": "go",
    "ci cd": "ci/cd",
    "ci-cd": "ci/cd",
}


def extract_skills(text: str) -> set:
    """Return the set of canonical skills found in a block of text."""
    if not text:
        return set()
    lowered = text.lower()
    found = set()
    for skill, pattern in _SKILL_PATTERNS:
        if pattern.search(lowered):
            found.add(skill)
    for alias, canonical in ALIASES.items():
        if re.search(rf"(?<!\w){re.escape(alias)}(?!\w)", lowered):
            found.add(canonical)
    return found


def skills_to_text(skills) -> str:
    """Join a collection of skills into a normalised string for vectorising."""
    return " ".join(sorted({s.lower() for s in skills}))
