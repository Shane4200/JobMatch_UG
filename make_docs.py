"""Generate the official JobMatch UG documentation as PDF files.

Uses fpdf2 (pure python) so no LaTeX toolchain is required.
Run:  py make_docs.py
Outputs to ./literature_review, ./methodology, etc. and ./01_Research_Proposal.pdf
"""

from pathlib import Path

from fpdf import FPDF

ROOT = Path(__file__).resolve().parent


class Doc(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("helvetica", "I", 8)
        self.set_text_color(120)
        self.cell(self.epw, 6, "JobMatch UG - Shane Munanura (M24B23/031)", align="R")
        self.ln(8)
        self.set_text_color(0)

    def footer(self):
        self.set_y(-15)
        self.set_font("helvetica", "I", 8)
        self.set_text_color(120)
        self.cell(self.epw, 6, f"Page {self.page_no()}", align="C")
        self.set_text_color(0)

    def h1(self, text):
        self.set_font("helvetica", "B", 15)
        self.ln(2)
        self.multi_cell(self.epw, 9, text)
        self.ln(2)

    def h2(self, text):
        self.set_font("helvetica", "B", 12)
        self.ln(2)
        self.multi_cell(self.epw, 7, text)
        self.ln(1)

    def para(self, text):
        self.set_font("helvetica", "", 11)
        self.multi_cell(self.epw, 6, text)
        self.ln(1)

    def bullet(self, text):
        self.set_font("helvetica", "", 11)
        self.multi_cell(self.epw, 6, "- " + text)

    def title_page(self, title, subtitle):
        self.add_page()
        self.ln(20)
        self.set_font("helvetica", "B", 13)
        self.multi_cell(self.epw, 8, "UGANDA CHRISTIAN UNIVERSITY", align="C")
        self.set_font("helvetica", "", 11)
        self.multi_cell(self.epw, 7, "FACULTY OF ENGINEERING, DESIGN AND TECHNOLOGY", align="C")
        self.multi_cell(self.epw, 7, "DEPARTMENT OF COMPUTING AND TECHNOLOGY", align="C")
        self.ln(18)
        self.set_font("helvetica", "B", 16)
        self.multi_cell(self.epw, 9, title, align="C")
        self.ln(6)
        self.set_font("helvetica", "", 12)
        self.multi_cell(self.epw, 7, subtitle, align="C")
        self.ln(20)
        self.set_font("helvetica", "", 11)
        self.multi_cell(self.epw, 7,
                        "By\nSHANE MUNANURA\nReg. No: M24B23/031    Access No: B28332\n"
                        "BSc Computer Science - Artificial Intelligence and Software Construction",
                        align="C")
        self.ln(12)
        self.multi_cell(self.epw, 7, "Supervisors:\nMr. Innocent Ndibatya (Main)\nMs. Desire Namanya (Co)",
                        align="C")
        self.ln(12)
        self.multi_cell(self.epw, 7, "September 2026", align="C")


def build_proposal():
    doc = Doc()
    doc.title_page(
        "JobMatch UG: An Explainable Job Matching and Job Scam Detection System for Ugandan Youth",
        "Research Proposal",
    )
    doc.add_page()
    doc.h1("Abstract")
    doc.para(
        "Youth unemployment remains one of Uganda's most persistent socio-economic challenges. "
        "Despite the increasing number of graduates from tertiary institutions, a growing mismatch "
        "exists between the skills possessed by job seekers and those required by employers. "
        "Additionally, fraudulent job advertisements on unmoderated platforms such as WhatsApp, "
        "Facebook and X expose desperate job seekers to financial exploitation."
    )
    doc.para(
        "This project proposes JobMatch UG, an explainable web-based system that matches a user's "
        "Curriculum Vitae to curated Ugandan ICT job adverts, identifies skill gaps and recommends "
        "free learning resources. It also integrates Job ScamGuard UG, an explainable hybrid "
        "(rule-based and machine learning) scam detector that explains its decisions in plain language."
    )
    doc.para(
        "The project follows the Design Science Research methodology (Peffers et al., 2007) and "
        "leverages Term Frequency-Inverse Document Frequency, cosine similarity and SHapley-style "
        "explanations (Lundberg & Lee, 2017). The outcome is a practical, Ugandan-contextualised "
        "tool that supports employability while protecting youth from predatory recruitment scams."
    )
    doc.h2("Keywords")
    doc.para("Job Matching; Skill Gap Analysis; Job Scam Detection; Explainable AI; SHAP; NLP; Youth Unemployment; Uganda; Design Science Research.")
    doc.add_page()
    doc.h1("1. Introduction")
    doc.h2("1.1 Background")
    doc.para(
        "Uganda has one of the youngest populations in the world, with over 78% below the age of 30 "
        "(UBOS, 2024). Youth unemployment remains high (ILO, 2024), driven by a skills mismatch "
        "(World Bank, 2019) and, increasingly, by online recruitment fraud (Button et al., 2014). "
        "Most Ugandan job boards list vacancies but provide no guidance on employability and no "
        "protection against fake adverts."
    )
    doc.h2("1.2 Problem Statement")
    doc.para(
        "Two problems persist: (1) job seekers cannot easily determine which opportunities fit their "
        "skills or what to improve; and (2) there is no accessible, localised, explainable tool to "
        "verify the legitimacy of job adverts circulating on social media."
    )
    doc.h2("1.3 Objectives")
    doc.para("General: To design, implement and evaluate an explainable web-based system (JobMatch UG) "
             "that matches Ugandan youth to suitable ICT jobs, identifies skill gaps, recommends learning "
             "resources and detects fraudulent job adverts.")
    doc.set_font("helvetica", "B", 11)
    doc.multi_cell(doc.epw, 6, "Specific objectives:")
    doc.bullet("Review literature on job matching, skill extraction, recruitment fraud and XAI.")
    doc.bullet("Curate a Ugandan-focused dataset of tech-related job adverts from public sources.")
    doc.bullet("Develop an explainable CV-to-job matching module using NLP techniques.")
    doc.bullet("Develop Job ScamGuard UG using a hybrid rule-based and ML approach with explainability.")
    doc.bullet("Implement skill gap analysis and personalised learning recommendations.")
    doc.bullet("Evaluate the system's functionality, usability and explainability.")
    doc.h2("1.4 Research Questions")
    doc.bullet("RQ1: How can skills be extracted from a CV and matched to Ugandan job requirements?")
    doc.bullet("RQ2: What red flags characterise recruitment scams in the Ugandan context?")
    doc.bullet("RQ3: How can XAI techniques justify recommendations and scam alerts?")
    doc.bullet("RQ4: To what extent is the system usable and helpful to Ugandan youth?")
    doc.h2("1.5 Scope")
    doc.para(
        "The project focuses on ICT roles advertised in Uganda, a manually curated public dataset, "
        "dummy CVs for testing, and explainable matching and scam detection. No sensitive student or "
        "personal institutional records are processed."
    )
    doc.add_page()
    doc.h1("2. Literature Review")
    doc.h2("2.1 Job Matching and Skill Gaps")
    doc.para(
        "Classical information retrieval represents relevance using TF-IDF and cosine similarity "
        "(Salton & McGill, 1983; Manning et al., 2008). Skill-based matching outperforms title-only "
        "matching (Malinowski et al., 2006), motivating this project's emphasis on explicit skill "
        "overlap alongside textual similarity."
    )
    doc.h2("2.2 Online Recruitment Fraud")
    doc.para(
        "Button et al. (2014) describe mass-marketing fraud and its impact on victims. Recruitment "
        "fraud exploits job seekers through urgency cues, requests for payment and vague descriptions. "
        "Few detection tools are localised to African contexts, a gap this project addresses."
    )
    doc.h2("2.3 Explainable AI")
    doc.para(
        "Lundberg and Lee (2017) introduced SHAP, a game-theoretic method assigning each feature a "
        "contribution to a prediction. Explainability builds trust in user-facing systems and is a core "
        "requirement of this project, where every match and scam flag must be justifiable to a "
        "non-technical user."
    )
    doc.add_page()
    doc.h1("3. Methodology")
    doc.para("This project adopts Design Science Research (Peffers et al., 2007):")
    doc.bullet("Problem identification - skills mismatch and recruitment fraud in Uganda.")
    doc.bullet("Objectives of a solution - explainable, localised, implementation-heavy system.")
    doc.bullet("Design and development - parser, matcher, ScamGuard, explainability layer.")
    doc.bullet("Demonstration - dummy CVs and real curated adverts.")
    doc.bullet("Evaluation - functionality, usability (Brooke, 1996) and explainability.")
    doc.bullet("Communication - report and presentation.")
    doc.h2("3.1 Data Collection")
    doc.para(
        "Job adverts are curated manually from BrighterMonday Uganda and Fuzu Uganda (public sources). "
        "The scam classifier is trained on a public Kaggle dataset (Shivam, 2019) together with "
        "Ugandan red-flag patterns. This avoids web scraping and any sensitive data."
    )
    doc.add_page()
    doc.h1("4. System Design")
    doc.h2("4.1 Architecture")
    doc.para("JobMatch UG is a Streamlit web application with seven modules:")
    doc.bullet("CV Parser - extracts text from PDF, DOCX and TXT files.")
    doc.bullet("Skill Extractor - maps text to a curated Ugandan ICT skills ontology.")
    doc.bullet("Job Matching Engine - TF-IDF cosine similarity plus explicit skill overlap.")
    doc.bullet("Skill Gap Analyser - aggregates missing skills across matched jobs.")
    doc.bullet("Recommender - prioritises gaps and links free learning resources.")
    doc.bullet("Job ScamGuard UG - hybrid red-flag rules and an ML classifier.")
    doc.bullet("Explainability Layer - per-skill contributions and transparent ML term weights.")
    doc.h2("4.2 User Interface")
    doc.para("Four tabs: CV Job Match, Skill Gap & Learning, ScamGuard UG, and About.")
    doc.add_page()
    doc.h1("5. Implementation")
    doc.para(
        "The system is implemented in Python. Matching uses scikit-learn TF-IDF vectorisation and "
        "cosine similarity blended (60/40) with explicit skill overlap. ScamGuard combines regular "
        "expression red-flag families (payment requests, urgency, vague descriptions, personal "
        "contacts, sensitive document requests) with a TF-IDF logistic-regression classifier, blended "
        "60/40. Explanations show per-skill contributions for matches and per-term weights for scam "
        "predictions. The interface is built with Streamlit and Altair."
    )
    doc.h1("6. Evaluation Plan")
    doc.para("Evaluation covers:")
    doc.bullet("Functionality - correct extraction, matching and flagging on known examples.")
    doc.bullet("Explainability - whether a non-technical user understands the output.")
    doc.bullet("Usability - System Usability Scale approach (Brooke, 1996).")
    doc.bullet("Relevance - actionability of the learning recommendations.")
    doc.h1("7. Ethical Considerations")
    doc.bullet("No sensitive student records are collected or processed.")
    doc.bullet("All job adverts come from public sources; personal contact details are removed.")
    doc.bullet("No account creation; uploaded CVs are processed in memory only.")
    doc.bullet("Scam alerts are advisory and never definitive.")
    doc.bullet("Every major decision is explainable to the end user.")
    doc.h1("8. Expected Contribution")
    doc.para(
        "A functional, localised, implementation-heavy artefact that addresses both employability and "
        "digital safety for Ugandan youth; a curated Ugandan tech-job dataset; and a practical "
        "demonstration of explainable AI in a social-impact application."
    )
    doc.add_page()
    doc.h1("References")
    refs = [
        "Brooke, J. (1996) 'SUS: A quick and dirty usability scale', in Usability Evaluation in Industry. Taylor & Francis, pp. 189-194.",
        "BrighterMonday (n.d.) Find jobs in Uganda. Available at: https://www.brightermonday.co.ug/",
        "Button, M., Lewis, C. and Tapley, J. (2014) 'Not a victimless crime: The impact of fraud on individual victims and their families', Security Journal, 27(1), pp. 36-54. doi:10.1057/sj.2012.11.",
        "Fuzu (n.d.) Jobs in Uganda. Available at: https://ug.fuzu.com/",
        "International Labour Organization (2024) Global Employment Trends for Youth 2024. Geneva: ILO.",
        "Lundberg, S.M. and Lee, S.-I. (2017) 'A unified approach to interpreting model predictions', in Advances in Neural Information Processing Systems 30, pp. 4765-4774.",
        "Malinowski, J., Keim, T., Wendt, O. and Weitzel, T. (2006) 'Matching people and jobs: A bilateral recommendation approach', in Proceedings of HICSS'06. IEEE.",
        "Manning, C.D., Raghavan, P. and Schutze, H. (2008) Introduction to Information Retrieval. Cambridge University Press. doi:10.1017/CBO9780511809071.",
        "Peffers, K., Tuunanen, T., Rothenberger, M.A. and Chatterjee, S. (2007) 'A design science research methodology for information systems research', Journal of Management Information Systems, 24(3), pp. 45-77. doi:10.2753/MIS0742-1222240302.",
        "Salton, G. and McGill, M.J. (1983) Introduction to Modern Information Retrieval. McGraw-Hill.",
        "Shivam, B. (2019) Real or Fake Fake Jobposting Prediction. Kaggle. Available at: https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction.",
        "Uganda Bureau of Statistics (2024) Statistical Abstract 2024. Available at: https://www.ubos.org/explore-statistics/statistical-abstract/",
        "World Bank (2019) Tertiary Education and Skills Program for Results: Uganda. Available at: https://projects.worldbank.org/",
    ]
    for r in refs:
        doc.set_font("helvetica", "", 10)
        doc.multi_cell(doc.epw, 5, r)
        doc.ln(1)
    out = ROOT / "01_Research_Proposal.pdf"
    doc.output(str(out))
    print("wrote", out.name)


if __name__ == "__main__":
    build_proposal()


