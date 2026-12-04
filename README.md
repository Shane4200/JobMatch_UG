# JobMatch UG

**An Explainable Job Matching and Job Scam Detection System for Ugandan Youth**

Shane Munanura (M24B23/031) - Uganda Christian University
BSc Computer Science (AI & Software Construction)

Decision support only: the system informs human judgement, it never replaces it.

## What it does

| Tab | Purpose |
|---|---|
| **CV Job Match** | Upload or paste a CV -> skill extraction, ranked Ugandan ICT jobs, per-skill explanations of the match score |
| **Skill Gap & Learning** | Aggregates missing skills across matched jobs, ranks them, and links free learning resources |
| **ScamGuard UG** | Paste a job advert -> explainable scam risk score from Ugandan red-flag rules + an ML classifier |
| **About** | Project background and methodology |

## Quick start

```bash
py -m pip install -r requirements.txt
py train.py            # trains and saves the ScamGuard classifier
py -m streamlit run app.py
```

Then open http://localhost:8501.

## Project layout

```
JobMatch_UG/
├── app.py                 Streamlit dashboard (4 tabs)
├── train.py               trains the ScamGuard ML classifier
├── make_docs.py           generates the research proposal PDF
├── test_core.py           headless test of all modules
├── requirements.txt
├── src/
│   ├── config.py          paths, skills ontology, scam patterns, risk bands
│   ├── data_loader.py     dataset loading
│   ├── cv_parser.py       PDF / DOCX / TXT parsing
│   ├── skills.py          skill extraction and normalisation
│   ├── matcher.py         TF-IDF + skill-overlap matching with explanations
│   ├── recommender.py     learning path from skill gaps
│   ├── scamguard.py       hybrid rule + ML scam detection with explanations
│   ├── data/
│   │   ├── ug_jobs.csv    curated Ugandan ICT job adverts
│   │   └── scam_jobs.csv  labelled scam / legitimate adverts
│   └── models/
│       └── scam_classifier.joblib
└── (documentation folders: abstract, introduction, methodology, ...)
```

## How the explainability works

- **Matching**: each required skill contributes equally to a skill-overlap score, which is blended 60/40 with TF-IDF cosine similarity. The dashboard shows the contribution of every matched and missing skill.
- **ScamGuard**: red-flag rule families each add weight, blended 60/40 with an ML probability. The dashboard shows the matched phrases and the ML terms pushing a prediction toward "scam".

## Presentation

- `presentation/JobMatch_UG_Project_Presentation.pptx` — 16-slide, 16:9 project defence deck with speaker notes.
- `presentation/JobMatch_UG_Project_Presentation.pdf` — PDF preview.
- `presentation/JobMatch_UG_Presentation_Guide.md` — full run-through, short 2–3 minute path and delivery tips.

## Data

Job adverts are curated manually from public Ugandan job boards (BrighterMonday Uganda, Fuzu Uganda). The scam classifier uses a public Kaggle dataset plus Ugandan red-flag patterns. No sensitive student or personal records are processed.

## Ethics

- No account creation; uploaded CVs are processed in memory only.
- Scam alerts are advisory and never definitive.
- Every major decision is explainable to the end user.
- Compliant in spirit with the Uganda Data Protection and Privacy Act, 2019.
