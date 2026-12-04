# JobMatch UG — Presentation Guide

**Deck:** `JobMatch_UG_Project_Presentation.pptx`  
**Format:** 16:9, 16 slides, editable, speaker notes included  
**Prepared:** December 2026  

## How to use this deck

- Full defence: slides 1–16, about 10–12 minutes including a short demo.
- Short 2–3 minute update: slides **1 → 2 → 8 → 10 → 11 → 12 → 16**.
- If participant evaluation is complete, update slide 13 with the SUS mean, task-success count, explainability mean and re-test outcomes before presenting.
- The deck deliberately does not invent participant results. The current evidence is the smoke test, regression output and headless UI verification.

## Slide-by-slide notes

### 01. JobMatch UG

Good morning. My name is Shane Munanura. JobMatch UG is an explainable job-matching and scam-detection prototype for Ugandan youth. The deck covers the problem, the design, the evidence that it runs, and how I evaluated whether users can understand and trust the output. The numbers on the right come from the real smoke test: a 66.3% top match, five prioritised skill gaps, and a 69.4% medium-risk scam score.

### 02. Finding a job is not just about seeing adverts

The problem is not simply access to adverts. First, opportunity is fragmented, so users do not know where to start. Second, skills are hard to read: neither the CV nor the advert becomes a clear next step. Third, fraud is expensive and often uses the same cues: payment, urgency, personal contacts and sensitive documents. The design challenge is therefore both usefulness and trust.

### 03. Turn the prototype into a trustworthy decision tool

The aim is not to rebuild the platform. It is to turn a working prototype into something users can understand and trust. There are four objectives: match jobs, explain the score, turn gaps into a learning path, and verify advert risk. Each objective maps to a visible feature in the interface.

### 04. A focused contribution, not a rebuild

Scope was deliberately bounded. In scope: running the existing local app, collecting usability evidence, and making a small number of high-priority fixes. Out of scope: scraping or expanding datasets, retraining the model, cloud deployment, and storing real personal data. This protects ethics and makes the project finishable within the available time.

### 05. Built on four practical ideas

Four established ideas shape the work. TF-IDF and cosine similarity provide text matching. Skill overlap adds explicit structure. Explainable AI means the interface exposes contributions instead of hiding them. ScamGuard combines rules with a classifier. And SUS gives a standard, comparable measure of usability.

### 06. Design Science, with a user-centred evaluation loop

The method is Design Science Research, with an explicit evaluation loop. The build track produces a modular local artefact and tests it. The evaluation track uses three realistic tasks, SUS and a five-item explainability rubric with coded participants. The project is deliberately iterative: evaluate, prioritise, fix, and re-test.

### 07. A modular, local-first architecture

The architecture is intentionally modular. Inputs are a CV, an advert and curated job data. The engine contains the parser, matcher, recommender and ScamGuard. The experience layer shows ranked matches, explanations, a learning path and risk red flags. Everything runs locally, and CVs are processed in memory rather than stored.

### 08. From CV to a ranked, explainable shortlist

Matching starts by parsing the CV and detecting known skills. The final score blends explicit skill overlap at 60 percent with TF-IDF cosine similarity at 40 percent. The example is real: Data Analyst at 66.3 percent, followed by Junior Data Engineer at 65.6. The important point is that the user can inspect the contributions, not just the final score.

### 09. A gap is only useful when it becomes a next step

The gap analyser aggregates missing skills across the shortlist. In the smoke test, Power BI appeared in two matched jobs, followed by JavaScript, React, Linux and problem solving. The interface then prioritises the gaps and attaches curated free resources. This is what turns a diagnosis into a next step.

### 10. ScamGuard UG: evidence, not a black-box verdict

ScamGuard reads the advert, checks five Ugandan red-flag families, blends that rule score with a machine-learning probability, and shows the risk band. The smoke test gives the suspicious advert 69.4 percent, medium risk, and the legitimate advert 16.3 percent, low risk. The interface shows the matched phrases and the ML terms so the user can inspect the evidence. It remains advisory.

### 11. Two small fixes that make the output usable

The evaluator pilot found two usability problems. CR-01 addresses empty or unreadable CV uploads, which produced a low-level parsing error; the fix returns a friendly message with filename context. CR-02 addresses a risk score shown without its band thresholds; the fix explains Low, Medium and High and reminds the user to verify the employer. Both were logged, regression-tested and confirmed in the rendered Streamlit UI.

### 12. Evidence that the system actually runs

This is the evidence that the system actually runs. Data validation passes with 30 jobs and 22 scam samples. The end-to-end smoke test passes. The regression suite confirms the two fixes and the existing matching and scam behaviour. The headless UI test rendered the real Streamlit app and confirmed the title, CV paste path, 66 percent match metric, ScamGuard action and the CR-02 caption. I also caught and fixed a scikit-learn version mismatch by aligning the environment, not by retraining.

### 13. Measuring usefulness, not just clicks

Evaluation measures usefulness in three tasks: match, upskill and verify. Participants use a synthetic CV and synthetic adverts, so no personal records are involved. The instruments are SUS, a five-item explainability rubric, task time and task success, with at least four re-tests after the fixes. The current evidence is the protocol and the genuine evaluator pilot; participant results will come only from completed session logs, not simulated data.

### 14. A controlled 14-day delivery plan

The project is planned and controlled as a 14-day delivery. At the evidence date, the baseline, evaluation kit, environment validation and both code fixes are complete. Participant sessions and closure are the remaining planned work. The planned budget is UGX 44,000 against a UGX 50,000 ceiling. CR-00 records the baseline shift, and CR-01 and CR-02 record the code changes. Every claim maps to a dated artefact.

### 15. What this project does not claim

I am explicit about limits. The dataset is small and curated, the evaluation uses synthetic materials, and the prototype is local. It does not claim production-grade fraud detection. The next steps are a larger representative corpus, a field study with real job seekers, calibration and bias testing, multilingual and low-bandwidth modes, and a secure hosted pilot.

### 16. Match. Upskill. Verify.

To conclude: JobMatch UG matches CVs with reasons, turns skill gaps into a learning path, and makes scam evidence visible while keeping the human in control. The contribution is a transparent, testable foundation for a more trustworthy job-search tool. Thank you. I am happy to take questions.

## Delivery tips

- Open with the problem, not the technology.
- Use the real numbers: 66.3% top match, 5 gaps, 69.4% vs 16.3% scam risk.
- Say clearly that ScamGuard is advisory and that humans remain in control.
- For questions about missing participant results, answer: the protocol and instruments are ready; only completed session logs will be reported, not simulated scores.
- Keep the repo link visible: `github.com/Shane4200/JobMatch_UG`.