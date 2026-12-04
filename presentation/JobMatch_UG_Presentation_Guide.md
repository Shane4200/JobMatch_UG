# JobMatch UG — SYE3104 Half-Practical Presentation Guide

**Student:** Shane Munanura · M24B23/031
**Course:** SYE3104 Software Project Management — half-practical (40 marks)
**Deck:** `JobMatch_UG_Project_Presentation.pptx` (15 slides) and matching PDF
**Baseline:** 27 November – 10 December 2026 · Budget ceiling UGX 50,000 · Planned UGX 44,000
**Sponsor / approving stakeholder:** Solomon OPIO · solomonopio@gmail.com

This guide is the speaking script for the deck. Each slide is labelled with the exam part it answers, so the examiner can follow the mark allocation directly. Total speaking time is about 10 minutes, leaving 5–8 minutes for questions.

---

## 1. Exam-to-slide map

| Exam part | Marks | Slides | What is shown |
|---|---|---|---|
| (a) Charter and feasibility | 4 | 3 | Problem, justification, objectives, deliverables, scope boundaries, success criteria, sponsor, assumptions |
| (b) Stakeholders and engagement | 3 | 4 | Stakeholder register with roles, interest/influence and engagement evidence |
| (c) WBS, schedule and budget | 9 | 5, 6, 7 | Ten work packages; linked Gantt with dependencies and milestones; itemised budget with contingency |
| (d) Risk, communication, quality | 5 | 8, 9 | Seven rated risks with owners and responses; communication plan; measurable acceptance criteria |
| (e) Execution and dated evidence | 7 | 10, 11 | Issue log, change records, progress updates, real screenshots of the running system |
| (f) Closure and handover | 6 | 12 | Acceptance status, handover, planned vs actual spend, lessons learned, archive index |
| (g) Decisions and defence | 6 | 13, 14 | Decision log and a structured response to delay, cost increase or scope change |
| Opening and close | — | 1, 2, 15 | Framing, exam alignment, lessons and hand-over |

---

## 2. Timing plan

| Slide | Part | Target time |
|---|---|---|
| 1–2 | Opening and alignment | 45 s |
| 3–4 | (a) and (b) | 2 min |
| 5–7 | (c) | 2 min 30 s |
| 8–9 | (d) | 1 min 30 s |
| 10–11 | (e) | 2 min |
| 12 | (f) | 45 s |
| 13–15 | (g) and close | 1 min 30 s |

---

## 3. Slide-by-slide script

### Slide 1 — Cover
Good morning. My name is Shane Munanura, M24B23/031. This presentation follows the seven evidence requirements in the SYE3104 half-practical paper: charter, stakeholders, WBS, schedule and budget, risk and quality, execution, closure, and defence. The project is a bounded component of my final-year JobMatch UG work: a user-centred evaluation plus two targeted fixes.

### Slide 2 — Exam alignment
This slide is the map. Each section is labelled with the exam part and mark allocation. The pack is the report, the editable schedule and budget, and the dated evidence folder. The deck separates completed work from pending external evidence rather than inventing results.

### Slide 3 — Part (a), 4 marks: charter and feasibility
The charter covers the problem, justification, measurable objectives, deliverables, scope boundaries, success criteria, sponsor and assumptions. The project is deliberately bounded to evaluation plus two fixes. The sponsor is Solomon OPIO. The assumptions keep the work local, ethical and within 14 days.

Key numbers to say: 10 documented sessions, at least 2 fixes, at least 4 re-tests, SUS mean from completed questionnaires, spend at or below UGX 44,000, written acceptance by 10 December.

### Slide 4 — Part (b), 3 marks: stakeholders
The stakeholder register defines roles, responsibilities, interest and influence. The sponsor approves. I am accountable for delivery. Participants P01 to P10 provide evidence but no personal data. The P00 pilot reviewer is internal and is not counted as a participant.

### Slide 5 — Part (c), 3 marks: WBS
Ten work packages, above the minimum of eight. The packages are deliverable-based, so each one ends in a named artefact such as the charter, evaluation kit, session logs, regression evidence or closure pack. The editable WBS is also in `Schedule.xlsx`.

### Slide 6 — Part (c), 4 marks: schedule
Ten work packages across 27 November to 10 December. The critical path runs through initiation, evaluation kit, peer testing, analysis, fixes, re-tests and closure. Dependencies and milestones are shown at the bottom and are editable in `Schedule.xlsx`. The Gantt bars use the planned dates from the report.

### Slide 7 — Part (c), 2 marks: budget
Four cost lines plus 10 per cent contingency. The planned total is UGX 44,000 against a UGX 50,000 ceiling, leaving UGX 6,000 headroom. The assumptions are an own laptop, free local software, no vendor payments and no cloud hosting. Actual spend is reconciled at closure.

### Slide 8 — Part (d), 5 marks: risk
Seven risks, each with probability, impact, priority, response, owner and status. The highest risks are the dependency mismatch and a session crash. The dependency risk was closed after environment validation; the crash risk is mitigated by smoke testing and an offline handout. Approval delay and participant availability remain monitored.

### Slide 9 — Part (d), 5 marks: communication and quality
The sponsor receives approval and closure messages; participants receive consent and reminders; the pilot reviewer receives issue findings; I keep a daily checklist. Quality is measurable: ten logs, SUS mean, explainability ratings, at least two fixes, four re-tests, no new critical defects, spend within budget and written acceptance.

### Slide 10 — Part (e), 7 marks: execution evidence
The issue log records seven genuine issues, including the dependency mismatch, the scikit-learn version mismatch, the empty-upload error and the missing risk-band explanation. CR-00 records the baseline shift; CR-01 and CR-02 record the fixes. Progress Update 1 compares actual work with the baseline schedule and budget. Progress Update 2 is scheduled for 7 December and will add the re-test outcomes and closure readiness. The actual system evidence is validation, smoke, regression and the headless UI test; the next slide adds real screenshots.

### Slide 11 — Part (e), running system
These are real screenshots from the local Streamlit app, captured on 4 December 2026. The first shows CV Job Match with ranked jobs and the per-skill explanation. The second shows the skill-gap chart and learning path. The third shows ScamGuard with the risk score, red flags and safety advice. They are evidence of the running system, not mock-ups.

Numbers visible on the running system: top match Data Analyst at 66.3 per cent; five prioritised gaps including power bi, javascript and react; suspicious advert 69.4 per cent Medium Risk against a legitimate advert at 16.3 per cent Low Risk (headless smoke test).

### Slide 12 — Part (f), 6 marks: closure
The acceptance sign-off form and email trail are prepared, but the sponsor signature is still pending. The handover record covers the report draft, schedule, budget, evidence folder and code. The archive index covers twelve folders plus the evidence index. No vendor, cloud or equipment agreements apply; printing and transport receipts are confirmed at closure. The lessons learned are environment-first, approval-first and evidence-daily.

### Slide 13 — Part (g), 4 marks: decisions
The submitted proposal governs scope; CR-00 records the baseline change instead of rewriting dates; a local compatible environment protects the existing code; ten participants strengthen the evidence; code work is limited to two or three fixes; scikit-learn is aligned rather than retrained; and CR-01/CR-02 fix the user-facing problems without changing the algorithm.

### Slide 14 — Part (g), 2 marks: scenario response
For a two-day delay, I would use backup participants, keep the milestone and log a change if dates move. If printing doubles, I would go digital-first and use contingency only if needed. If an extra feature is requested, I would decline or swap it under the existing scope; a formal CR only if time and approval allow. The sequence is always impact, options, recommendation, approval, baseline update and evidence.

### Slide 15 — Close
To close: the project keeps the good parts of the planning, learns from the environment and approval delays, and hands over a complete evidence set. The report draft, schedule, budget, evidence index, validation and regression outputs, fixes and this deck are ready. Thank you. I am happy to take questions.

---

## 4. Numbers you must be able to defend

| Claim | Value | Source |
|---|---|---|
| Jobs loaded | 30 Ugandan job rows | `smoke_test.py`, validation output |
| Top match | Data Analyst at 66.3% | Headless smoke test and CV Job Match screenshot |
| Skill gaps | 5 prioritised gaps | Skill Gap screenshot and `smoke_test.py` |
| Suspicious advert | 69.4% Medium Risk | `smoke_test.py` (synthetic advert) |
| Legitimate advert | 16.3% Low Risk | `smoke_test.py` |
| Planned budget | UGX 44,000 | `Budget.xlsx` |
| Budget ceiling | UGX 50,000 | Exam brief |
| Contingency | UGX 4,000 (10%) | `Budget.xlsx` |
| Work packages | 10 | `Schedule.xlsx` |
| Risks | 7 rated | Risk register |
| Participants | P01–P10 planned | Evaluation kit and revised baseline |
| Screenshot date | 4 December 2026 | Screenshot metadata and DOM text |

Do not quote a participant SUS score, approval date or actual spend until the signed forms and receipts exist.

---

## 5. Likely questions and honest answers

**Why did the baseline change from 8 to 10 participants?**
The original plan was 8 participants from 16–29 November. Recruitment and the environment fix pushed the start to 27 November, and the sponsor agreed that 10 participants would give a stronger SUS base. This is recorded as CR-00 with the old and new baselines, not hidden by editing old dates.

**Why is the report still a draft?**
Because the report is evidence-led. Ten signed consent records, SUS scores, task times, four re-test outcomes, receipts and the sponsor signature are still outstanding. The draft states this plainly; publishing invented results would be misconduct.

**What exactly did you build or change?**
Two targeted fixes: CR-01 makes the CV parser recover from empty or unreadable files with a clear message instead of a low-level error; CR-02 explains the ScamGuard risk band at the point of use. Both are covered by regression tests and the Streamlit AppTest.

**Did you retrain the model or expand the dataset?**
No. The model was trained on scikit-learn 1.8.0 and the first environment ran 1.6.1. I aligned the runtime to 1.8.0 rather than retraining or changing the data. That kept the work inside the approved scope.

**How do you know the screenshots are real?**
They were captured on 4 December 2026 from the local Streamlit app at 127.0.0.1:8501 by driving Microsoft Edge through the DevTools Protocol. The DOM text captured at the same time is stored beside the images in `09_Execution_Evidence\Screenshots`.

**What would you do differently?**
Validate the local environment before scheduling users, obtain written approval before starting, and keep the change log and evidence index current from day one.

**What if the examiner asks for a change now?**
Use the response framework on slide 14: state the impact, list options, recommend one, get approval, update the baseline and file the evidence. No silent change.

---

## 6. Before you present — checklist

- [ ] Report PDF exported from the current draft (13 pages).
- [ ] `Schedule.xlsx` and `Budget.xlsx` open cleanly and show the same dates and figures as the deck.
- [ ] Screenshots present under `09_Execution_Evidence\Screenshots`.
- [ ] Deck opens in PowerPoint with fonts intact; PDF backup loaded on the presentation machine.
- [ ] This guide printed or open on a second screen.
- [ ] Do not claim signed approval, participant scores or actual spend until those records exist.

---

## 7. Files in the defence folder

| File | Purpose |
|---|---|
| `JobMatch_UG_Project_Presentation.pptx` | Editable 15-slide deck |
| `JobMatch_UG_Project_Presentation.pdf` | Fixed-layout backup for projection |
| `JobMatch_UG_Presentation_Guide.md` | This speaking guide and Q&A preparation |
| `2026-12-01_Presentation_Script_v0.1.md` | Earlier script, retained for history |
