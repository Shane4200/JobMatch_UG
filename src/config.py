"""JobMatch UG configuration: paths, skills ontology, scam patterns, risk bands."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "src" / "data"
MODELS_DIR = ROOT / "src" / "models"
JOBS_CSV = DATA_DIR / "ug_jobs.csv"
SCAM_CSV = DATA_DIR / "scam_jobs.csv"
SCAM_MODEL = MODELS_DIR / "scam_classifier.joblib"

# ---------------------------------------------------------------------------
# Curated skills ontology for the Ugandan ICT job market
# ---------------------------------------------------------------------------
SKILLS = [
    # Programming
    "python", "java", "javascript", "typescript", "c#", "c++", "php", "ruby",
    "kotlin", "swift", "go", "r", "dart", "sql",
    # Web & Mobile
    "react", "angular", "vue", "node.js", "django", "flask", "laravel",
    "flutter", "react native", "html", "css", "bootstrap", "tailwind",
    # Data & AI
    "machine learning", "deep learning", "data analysis", "data science",
    "pytorch", "tensorflow", "scikit-learn", "pandas", "numpy", "power bi",
    "tableau", "excel", "shap", "nlp", "computer vision",
    # Cloud & DevOps
    "aws", "azure", "google cloud", "docker", "kubernetes", "git", "github",
    "ci/cd", "linux",
    # Databases
    "mysql", "postgresql", "mongodb", "sqlite",
    # Networking & Security
    "networking", "cisco", "firewall", "cybersecurity", "penetration testing",
    # Soft skills
    "communication", "teamwork", "problem solving", "time management",
    "project management", "leadership", "critical thinking",
]

# Skills that commonly appear across postings, used for gap prioritisation
HIGH_DEMAND_SKILLS = [
    "python", "sql", "git", "communication", "excel", "javascript",
    "react", "docker", "aws", "data analysis",
]

# ---------------------------------------------------------------------------
# Scam red-flag patterns (Ugandan context)
# ---------------------------------------------------------------------------
SCAM_PATTERNS = {
    "payment_request": [
        r"\bregistration fee\b", r"\bshortlisting fee\b", r"\bapplication fee\b",
        r"\bpay\b.{0,25}\b(to apply|to be shortlisted|registration)\b",
        r"\bfee\b.{0,20}\b(ugx|shs|shillings)\b", r"\bmobile money\b",
        r"\bsend money\b", r"\bdeposit\b.{0,20}\b(ugx|shs)\b",
        r"\bprocessing fee\b", r"\btraining fee\b", r"\buniform fee\b",
    ],
    "urgency_pressure": [
        r"\burgent(ly)?\b", r"\bimmediate start\b", r"\bact now\b",
        r"\blimited slots?\b", r"\bfirst come first served\b",
        r"\bapply within \d+ hours?\b", r"\bonly \d+ slots?\b",
    ],
    "vague_description": [
        r"\bgood salary\b(?!\s*\d)", r"\battractive salary\b",
        r"\bearn up to\b", r"\bunlimited earning\b", r"\bno experience needed\b",
        r"\bwork from home.{0,15}earn\b",
    ],
    "personal_contact": [
        r"\bwhatsapp\b", r"\b0[37]\d{8}\b", r"\+256\s?[37]\d{8}",
        r"\b@g?mail\.com\b", r"\btext me\b", r"\bcall this number\b",
    ],
    "sensitive_documents": [
        r"\bsend.{0,20}\bnational id\b", r"\bsend.{0,20}\bnin\b",
        r"\bshare.{0,20}\bbank details?\b", r"\bpassport.{0,15}send\b",
        r"\bphoto of.{0,15}\bid\b",
    ],
}

# Human-readable advice keyed to each red-flag family
SCAM_ADVICE = {
    "payment_request": "Never pay money to apply, register or be shortlisted for a job in Uganda. Legitimate employers do not charge candidates.",
    "urgency_pressure": "Be cautious of adverts that pressure you to act immediately. Genuine recruiters give reasonable deadlines.",
    "vague_description": "Vague duties and unrealistic salary promises are common in fake adverts. Ask for a detailed job description.",
    "personal_contact": "Official vacancies are advertised through company channels, not personal WhatsApp or Gmail accounts.",
    "sensitive_documents": "Do not send National IDs, NINs or bank details before you have verified the employer and signed a contract.",
}

# Risk bands for match scores
MATCH_BANDS = [
    (75, "Strong Match", "#1a7f37"),
    (55, "Good Match", "#9a6700"),
    (35, "Partial Match", "#bc4c00"),
    (0, "Weak Match", "#cf222e"),
]

# Scam risk bands
SCAM_BANDS = [
    (70, "High Risk", "#cf222e"),
    (40, "Medium Risk", "#bc4c00"),
    (0, "Low Risk", "#1a7f37"),
]


def match_band(score: float):
    for threshold, label, colour in MATCH_BANDS:
        if score >= threshold:
            return label, colour
    return MATCH_BANDS[-1][1], MATCH_BANDS[-1][2]


def scam_band(score: float):
    for threshold, label, colour in SCAM_BANDS:
        if score >= threshold:
            return label, colour
    return SCAM_BANDS[-1][1], SCAM_BANDS[-1][2]
