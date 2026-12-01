# JobMatch UG - Project Construction & Implementation Guide

**Student:** Shane Munanura (M24B23/031)  
**Programme:** BSc Computer Science (Artificial Intelligence & Software Construction)  
**Institution:** Uganda Christian University, Faculty of Engineering, Design and Technology, Department of Computing and Technology  
**Supervisors:** Mr. Innocent Ndibatya (Main), Ms. Desire Namanya (Co-Supervisor)  
**Date:** September 2026  

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Problem Statement](#2-problem-statement)
3. [Objectives](#3-objectives)
4. [Justification](#4-justification)
5. [Related Work and Theoretical Foundation](#5-related-work-and-theoretical-foundation)
6. [System Architecture](#6-system-architecture)
7. [Data Design](#7-data-design)
8. [Algorithm Design](#8-algorithm-design)
9. [Explainability Design (XAI)](#9-explainability-design-xai)
10. [ScamGuard UG - Hybrid Detection](#10-scamguard-ug---hybrid-detection)
11. [Implementation Details](#11-implementation-details)
12. [User Interface Design](#12-user-interface-design)
13. [Security, Privacy & Ethics](#13-security-privacy--ethics)
14. [Testing and Validation](#14-testing-and-validation)
15. [Deployment Guide](#15-deployment-guide)
16. [How to Demonstrate (Viva/Panel)](#16-how-to-demonstrate-vivapanel)
17. [Strengths, Limitations & Future Work](#17-strengths-limitations--future-work)
18. [References](#18-references)
19. [Appendix: Quick Commands](#19-appendix-quick-commands)

---


## 1. Executive Summary

JobMatch UG is an explainable, web-based decision-support system that addresses two interlinked challenges affecting Ugandan youth: (1) the mismatch between graduate skills and employer requirements, and (2) the rise of fraudulent recruitment adverts circulated on unmoderated platforms such as WhatsApp and Facebook.

The system parses a CV, extracts skills against a curated Ugandan ICT skills ontology, matches it to a curated dataset of jobs, internships and graduate trainee opportunities, identifies skill gaps and recommends free learning resources. It also integrates **Job ScamGuard UG**, a hybrid (rule-based + Machine Learning) scam detector that flags potentially fraudulent adverts and explains why in plain language using transparent term weights.

The artefact is built following the Design Science Research (DSR) methodology (Peffers et al., 2007) and applies explainable AI principles (Lundberg & Lee, 2017). 


## 2. Problem Statement

- **Skills mismatch:** Existing Ugandan job boards function as passive vacancy lists. Job seekers manually compare CVs to adverts with little guidance on what to improve to become competitive (Malinowski et al., 2006; World Bank, 2019).
- **Recruitment fraud:** Fraudsters post fictitious jobs requesting registration/shortlisting/processing fees, personal details or bank information via WhatsApp/Gmail (Button et al., 2014). Few accessible, localised and explainable tools exist to help youth verify adverts.
- **Opportunity gap:** Fresh graduates and final-year students struggle to find genuine internships and graduate trainee programmes; existing platforms often bury them or conflate them with experienced roles.


## 3. Objectives

### General Objective
To design, implement and evaluate an explainable web-based system (JobMatch UG) that matches Ugandan youth to suitable ICT jobs, internships and graduate trainee opportunities, identifies skill gaps, recommends learning resources and detects potentially fraudulent job adverts.

### Specific Objectives
1. Review literature on job matching, skill extraction, recruitment fraud and XAI.
2. Curate a Ugandan-focused dataset of tech-related jobs, internships and graduate trainees from public sources.
3. Develop an explainable CV-to-job matching module using NLP techniques.
4. Develop Job ScamGuard UG (hybrid + explainable) for advert scam detection.
5. Implement skill gap analysis and personalised learning recommendations.
6. Evaluate functionality, usability and explainability.

## 4. Justification

- **Local relevance:** Directly addresses youth unemployment and scam trends frequently reported in Uganda.
- **Pragmatic & ethical:** Uses only public data, no sensitive student records, processes CVs in memory, scam alerts are advisory.
- **Academic alignment:** Applies XAI principles explored in the SLR and satisfies the "implementation-heavy" requirement (multiple integrated modules).
- **Pragmatic value:** Teaches users *why* they don't match and *what* to do about it, whilst protecting them from scams.


## 5. Related Work and Theoretical Foundation

| Source | Relevance |
|---|---|
| Salton & McGill (1983); Manning et al. (2008) | TF-IDF and cosine similarity for relevance ranking |
| Malinowski et al. (2006) | Bilateral/skill-based matching is more effective than title-only search |
| Button et al. (2014) | Mass-marketing/recruitment fraud taxonomy and victim impact |
| Lundberg & Lee (2017) | SHAP - unified, consistent feature attributions for explainability |
| Peffers et al. (2007) | Design Science Research methodology |
| Brooke (1996) | System Usability Scale (evaluation approach) |
| UBOS (2024); ILO (2024); World Bank (2019) | Contextual justification for Uganda |


## 6. System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Streamlit UI (app.py)                    │
│  CV Job Match | Skill Gap & Learning | ScamGuard UG | About    │
└─────────────────────────────┬─────────────────────────────────────┘
                              │
┌─────────────────────────────▼─────────────────────────────────────┐
│                        Core Modules (src/)                       │
├─────────────┬──────────┬───────────┬────────────┬─────────────────┤
│ cv_parser   │ skills   │ matcher   │ recommender │ scamguard       │
│ data_loader │ config   │           │            │                 │
└─────────────┴──────────┴───────────┴────────────┴─────────────────┘
                              │
                ┌─────────────┴─────────────┐
              CSV Data                Trained Model
           (ug_jobs.csv)        (scam_classifier.joblib)
```


## 7. Data Design

### 7.1 `src/data/ug_jobs.csv` (30 rows)
| Column | Type | Description |
|---|---|---|
| job_id | string | Unique identifier (J001-J030) |
| job_title | string | Role title |
| company | string | Organisation (public entities/startups) |
| location | string | Kampala/Remote |
| description | string | Duties/responsibilities |
| requirements | string | Qualifications/requirements |
| skills_required | string | Semicolon-delimited canonical skills |
| employment_type | string | Full-time \| Internship \| Training \| Remote |
| source | string | BrighterMonday/Fuzu |

Includes: 23 Full-time, 3 Internship, 2 Training, 2 Remote.

### 7.2 `src/data/scam_jobs.csv` (22 rows)
| Column | Type | Description |
|---|---|---|
| text | string | Job advert text |
| label | int | 1 = scam/fake, 0 = legitimate |

### 7.3 Skills Ontology (`src/config.py`)
Covers programming, web/mobile, data/AI, cloud/devops, databases, networking/security and soft skills. `HIGH_DEMAND_SKILLS` used for prioritisation.


## 8. Algorithm Design

### 8.1 Skill Extraction
1. Normalise to lowercase
2. Match against curated ontology using word-boundary regex (handles `c++`, `c#`, `node.js`, `ci/cd`)
3. Apply common aliases (`ml`->`machine learning`, `js`->`javascript`, `postgres`->`postgresql`)

### 8.2 CV-to-Job Matching
For each job advert, build corpus from `skills_required` + full text. Fit `TfidfVectorizer(stop_words='english')` on all jobs. Transform CV.

```
tfidf_score = cosine_similarity(cv_vec, job_matrix)
skill_overlap = |cv_skills ∩ required_skills| / |required_skills|  (if required non-empty)
final_score = (0.6 * skill_overlap + 0.4 * tfidf_score) * 100
```

Weights (0.6/0.4) prioritise explicit skill evidence while still leveraging textual context. Results sorted descending, top-N returned.

### 8.3 Skill Gap Aggregation
Count frequency of each missing skill across ranked results, prioritise by (frequency desc, high-demand first).

### 8.4 Learning Recommendations
Map missing skills to curated free resources (freeCodeCamp, Kaggle Learn, MDN, AWS Skill Builder, netacad etc) with priority tags.


## 9. Explainability Design (XAI)

- **Per-job breakdown**: matched vs missing skills, explicit weights, reason per skill
- **Visualisation**: horizontal bar chart of skill contributions (Altair)
- **Global view**: "Top gaps across matched jobs" bar chart
- **Actionable**: "Why this score?" section demystifies the ranking


## 10. ScamGuard UG - Hybrid Detection

### 10.1 Rule-Based Layer
Five families with regex patterns (Ugandan-relevant):
1. `payment_request` (fees, mobile money, deposit)
2. `urgency_pressure` (urgent, limited slots, act now)
3. `vague_description` (no experience needed, earn up to, unlimited)
4. `personal_contact` (WhatsApp, personal Gmail, 07x numbers)
5. `sensitive_documents` (National ID/NIN, bank details, passport)

### 10.2 ML Layer
`sklearn.Pipeline(TfidfVectorizer(ngram_range=(1,2), max_features=5000, stop_words='english') + LogisticRegression(max_iter=1000, class_weight='balanced'))` trained on labelled `scam_jobs.csv`. Persisted as `src/models/scam_classifier.joblib`.

### 10.3 Fusion
```
if model: score = 0.6 * rule_score + 0.4 * ml_probability
else:     score = rule_score
rule_score = min(n_flags * 25, 100)
```

### 10.4 Explanations
- Matched phrases per red-flag family with tailored advice
- Top ML-contributing tokens (positive coefficients weighted by TF) shown as bars
- Human-readable "Apply safely" tips
- Bands: Low/Medium/High Risk with colours


## 11. Implementation Details

| File | Purpose |
|---|---|
| `app.py` | Streamlit dashboard (4 tabs), caching, explainability UI |
| `train.py` | Trains and persists scam classifier |
| `validate.py` | Schema validation |
| `smoke_test.py` | Headless integration test |
| `src/config.py` | Paths, ontology, patterns, bands, helpers |
| `src/skills.py` | Extraction, aliases, normalisation |
| `src/data_loader.py` | CSV loading with semicolon skill split |
| `src/cv_parser.py` | pdfplumber / python-docx / txt parsing |
| `src/matcher.py` | Matching, contributions, gap aggregation |
| `src/recommender.py` | Learning path builder |
| `src/scamguard.py` | Rules, ML, explanations, scoring |

**Dependencies:** streamlit, pandas, numpy, scikit-learn, shap, pdfplumber, python-docx, matplotlib, altair, joblib, fpdf2.


## 12. User Interface Design

| Tab | Key Elements |
|---|---|
| **CV Job Match** | File uploader / paste, detected skills, sliders, ranked cards with expanders, "Why this score?" chart, skill tables |
| **Skill Gap & Learning** | Top gaps chart, prioritised learning path with free resource links |
| **ScamGuard UG** | Text area, risk metric + band, flags table, ML term contributions, "Apply safely" advice |
| **About** | Methodology, principles, data notes |

Design principles: clarity, transparency (show numbers/reasons), actionability, Ugandan context.


## 13. Security, Privacy & Ethics

| Principle | Implementation |
|---|---|
| **Data minimisation** | Only CV text in memory for analysis; no persistent user storage. |
| **No sensitive records** | No student academic records accessed/required. |
| **Public data** | Jobs curated from public sources; personal details removed. |
| **Advisory only** | Scam alerts say "verify before applying", never "guaranteed scam". |
| **Explainability** | Every recommendation and flag justifiable. |
| **Transparency** | Methodology documented; open logic. |
| **Localisation** | Addresses Uganda-specific issues. |

Aligned with Uganda Data Protection and Privacy Act, 2019 principles (data minimisation, purpose limitation).


## 14. Testing and Validation

| Test | Command | Expected |
|---|---|---|
| Schema validation | `py validate.py` | All checks pass (30 jobs incl. internships/training, 22 scam samples, model loads) |
| Core integration | `py smoke_test.py` | All modules OK, scam outscores legit, explanations generated |
| App syntax | `py -c "import ast; ast.parse(open('app.py').read()); print('ok')"` | OK |
| Model training | `py train.py` | Saves classifier, reports accuracy |

All tests pass on the current build.


## 15. Deployment Guide

### Prerequisites
- Python 3.10+ (tested conceptually on 3.13)
- Windows/Linux/Mac

### Setup
```bash
cd JobMatch_UG
py -m pip install -r requirements.txt
py train.py
py validate.py
py smoke_test.py
```

### Run
```bash
py -m streamlit run app.py
# Open http://localhost:8501
```

### Troubleshooting
- If pdfplumber fails on some PDFs: try DOCX/TXT
- If model missing: run `py train.py`
- If encoding issues: ensure UTF-8 files


## 16. How to Demonstrate (Viva/Panel)

**Time: 2-3 minutes**

1. **Problem (15-20s)**: "JobMatch UG addresses the skills mismatch and the rise of job scams targeting Ugandan youth, including internships and graduate trainee opportunities."
2. **CV Match (40-50s)**: Upload/paste a CV. Show top matches, note Internship/Training appear, explain the "Why this score?" chart.
3. **Skill Gap + Learning (30-40s)**: Go to Skill Gap tab, show top gaps and click a free resource.
4. **ScamGuard (40-50s)**: Paste the scam example `URGENT HIRING! Pay registration fee via mobile money 0771234567...` Show High/Medium risk, red flags, ML terms, "Apply safely" advice. Then paste a legit advert and show Low Risk.
5. **Close (10s)**: "It's decision support with full explainability - users see why and what to do. No sensitive data collected."

**Key points to mention:** DSR, TF-IDF+skill overlap, hybrid rules+ML, SHAP-inspired explanations, localised to Uganda, advisory only.


## 17. Strengths, Limitations & Future Work

### Strengths
- Implementation-heavy multi-module system
- Genuine explainability (not just confidence %)
- Localised to Uganda (internships, trainees, scam patterns)
- Ethical by design (no sensitive data, advisory)
- Demo-ready and testable

### Limitations
- Small curated job set (30) - sufficient for demo, expandable
- Skill ontology is curated (not exhaustive)
- Scam classifier trained on small sample + public dataset - good for demo
- English-only
- No live scraping (intentional for ethics/legal)

### Future Work
- Expand to more sectors/regions and grow the curated dataset
- Integrate ATS-style parsing improvements
- Add multilingual support
- Deploy with privacy-preserving logging
- Periodic retraining of scam classifier
- Add job alerts and saved opportunities


## 18. References

1. Brooke, J. (1996) SUS: A quick and dirty usability scale. In *Usability Evaluation in Industry*. Taylor & Francis, pp. 189-194.
2. Button, M., Lewis, C. & Tapley, J. (2014) Not a victimless crime: The impact of fraud on individual victims and their families. *Security Journal*, 27(1), 36-54. https://doi.org/10.1057/sj.2012.11
3. International Labour Organization (2024) *Global Employment Trends for Youth 2024*. https://www.ilo.org/
4. Lundberg, S.M. & Lee, S.-I. (2017) A unified approach to interpreting model predictions. *NeurIPS 30*, 4765-4774.
5. Malinowski, J. et al. (2006) Matching people and jobs. *HICSS'06*. IEEE. https://doi.org/10.1109/HICSS.2006.403
6. Manning, C.D., Raghavan, P. & Schütze, H. (2008) *Introduction to Information Retrieval*. Cambridge. https://doi.org/10.1017/CBO9780511809071
7. Peffers, K. et al. (2007) A design science research methodology for information systems research. *J. Management Information Systems*, 24(3), 45-77. https://doi.org/10.2753/MIS0742-1222240302
8. Salton, G. & McGill, M.J. (1983) *Introduction to Modern Information Retrieval*. McGraw-Hill.
9. Shivam, B. (2019) *Real or Fake Fake Jobposting Prediction*. Kaggle. https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction
10. Uganda Bureau of Statistics (2024) *Statistical Abstract 2024*. https://www.ubos.org/
11. World Bank (2019) *Tertiary Education and Skills Program for Results: Uganda*. https://projects.worldbank.org/


## 19. Appendix: Quick Commands

```bash
# Setup
py -m pip install -r requirements.txt
py train.py
py validate.py
py smoke_test.py

# Run app
py -m streamlit run app.py

# Regenerate proposal PDF
py make_docs.py
```

**All files located at:** `C:\Users\hp\OneDrive\Desktop\JobMatch_UG\`
