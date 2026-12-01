"""JobMatch UG: Explainable Job Matching and Job Scam Detection for Ugandan Youth.

Streamlit dashboard with four tabs:
  1. CV Job Match      - parse a CV, match to Ugandan jobs, explain the fit.
  2. Skill Gap         - aggregate missing skills and a learning path.
  3. ScamGuard UG      - paste a job advert and get an explainable scam risk score.
  4. About             - project background and methodology.
"""

from pathlib import Path

import altair as alt
import joblib
import pandas as pd
import streamlit as st

from src.config import SCAM_MODEL, match_band
from src.cv_parser import parse_cv
from src.data_loader import load_jobs
from src.matcher import aggregate_gaps, match_cv
from src.recommender import build_learning_path
from src.scamguard import ml_explain, score_advert
from src.skills import extract_skills

st.set_page_config(page_title="JobMatch UG", page_icon="🎯", layout="wide")


@st.cache_data
def get_jobs():
    return load_jobs()


@st.cache_resource
def get_scam_model():
    if SCAM_MODEL.exists():
        return joblib.load(SCAM_MODEL)
    return None


def main():
    st.title("🎯 JobMatch UG")
    st.caption(
        "Explainable job matching, internships and graduate training opportunities for Ugandan youth. "
        "Includes Job ScamGuard UG to help detect fraudulent adverts. Decision support only — always verify an employer through official channels."
    )

    jobs = get_jobs()
    scam_model = get_scam_model()

    tab_match, tab_gap, tab_scam, tab_about = st.tabs(
        ["CV Job Match", "Skill Gap & Learning", "ScamGuard UG", "About"]
    )

    cv_text = st.session_state.get("cv_text", "")

    with tab_match:
        cv_text = render_match_tab(jobs, cv_text, scam_model)

    with tab_gap:
        render_gap_tab(jobs, cv_text)

    with tab_scam:
        render_scam_tab(scam_model)

    with tab_about:
        render_about_tab()


def render_match_tab(jobs, cv_text, scam_model):
    st.subheader("Match your CV to Ugandan jobs, internships & graduate training")
    st.write(
        "Upload a CV (PDF, DOCX or TXT) or paste the text. "
        "The engine extracts your skills and ranks curated Ugandan ICT jobs, internships and graduate trainee opportunities."
    )

    col_upload, col_paste = st.columns(2)
    with col_upload:
        uploaded = st.file_uploader("Upload CV", type=["pdf", "docx", "txt"])
        if uploaded is not None:
            try:
                cv_text = parse_cv(uploaded.name, uploaded.read())
                st.session_state["cv_text"] = cv_text
                st.success(f"Parsed {uploaded.name} ({len(cv_text)} characters).")
            except Exception as exc:  # noqa: BLE001
                st.error(f"Could not read that file: {exc}")

    with col_paste:
        pasted = st.text_area("Or paste your CV text", value=cv_text, height=180)
        if pasted and pasted != cv_text:
            cv_text = pasted
            st.session_state["cv_text"] = cv_text

    if not cv_text or not cv_text.strip():
        st.info("Provide a CV above to see your matches.")
        return cv_text

    cv_skills = extract_skills(cv_text)
    st.markdown("**Skills detected in your CV**")
    if cv_skills:
        st.write(" ".join(f"`{s}`" for s in sorted(cv_skills)))
    else:
        st.warning("No known skills were detected. Add more detail to your CV.")

    top_n = st.slider("How many jobs to show", 3, 15, 8)
    results = match_cv(cv_text, jobs, top_n=top_n)

    if not results:
        st.warning("No matches found.")
        return cv_text

    best = results[0]
    band, colour = match_band(best.score)
    c1, c2, c3 = st.columns(3)
    c1.metric("Best match", f"{best.score:.0f}%", band)
    c2.metric("Jobs considered", len(jobs))
    c3.metric("Skills detected", len(cv_skills))

    st.divider()
    st.subheader("Ranked matches")
    for r in results:
        band, colour = match_band(r.score)
        with st.expander(f"{r.score:.0f}%  ·  {r.job_title} — {r.company} ({r.location})  ·  {band}"):
            st.progress(min(int(r.score), 100) / 100)
            a, b = st.columns(2)
            with a:
                st.markdown("**Matched skills**")
                st.write(", ".join(r.matched_skills) or "—")
            with b:
                st.markdown("**Missing skills**")
                st.write(", ".join(r.missing_skills) or "—")

            st.markdown("**Why this score?** (explainability)")
            contrib_df = pd.DataFrame(r.contributions).head(12)
            if not contrib_df.empty:
                chart = (
                    alt.Chart(contrib_df)
                    .mark_bar()
                    .encode(
                        x=alt.X("weight:Q", title="Contribution to score"),
                        y=alt.Y("skill:N", sort="-x", title=None),
                        color=alt.Color(
                            "status:N",
                            scale=alt.Scale(
                                domain=["matched", "missing"],
                                range=["#1a7f37", "#cf222e"],
                            ),
                            legend=alt.Legend(title="Skill status"),
                        ),
                        tooltip=["skill", "status", "weight", "reason"],
                    )
                    .properties(height=max(120, len(contrib_df) * 24))
                )
                st.altair_chart(chart, use_container_width=True)
            st.caption(f"Textual similarity (TF-IDF): {r.tfidf_score} · Skill overlap: {r.skill_score}")

    st.session_state["match_results"] = results
    return cv_text


def render_gap_tab(jobs, cv_text):
    st.subheader("Skill gap analysis and learning path")
    results = st.session_state.get("match_results")
    if not results:
        if not cv_text:
            st.info("Go to the CV Job Match tab and provide a CV first.")
            return
        results = match_cv(cv_text, jobs, top_n=8)

    gaps = aggregate_gaps(results)
    if not gaps:
        st.success("No gaps found across the matched jobs — impressive!")
        return

    gap_df = pd.DataFrame(gaps, columns=["skill", "missing_in_n_jobs"])
    chart = (
        alt.Chart(gap_df.head(12))
        .mark_bar()
        .encode(
            x=alt.X("missing_in_n_jobs:Q", title="Number of matched jobs requiring this skill"),
            y=alt.Y("skill:N", sort="-x", title=None),
            color=alt.value("#bc4c00"),
            tooltip=["skill", "missing_in_n_jobs"],
        )
        .properties(height=320)
    )
    st.altair_chart(chart, use_container_width=True)

    st.markdown("### Recommended learning path")
    path = build_learning_path([g[0] for g in gaps[:10]])
    for item in path:
        tag = "High priority" if item["priority"] == "High" else "Medium"
        st.markdown(f"**{item['skill']}** — _{tag}_")
        if item["resources"]:
            for name, url in item["resources"]:
                st.markdown(f"- [{name}]({url})")
        else:
            st.markdown("- Search free tutorials on freeCodeCamp, YouTube or Coursera (audit mode).")


def render_scam_tab(scam_model):
    st.subheader("ScamGuard UG — check a job advert")
    st.write(
        "Paste a job advert circulating on WhatsApp, Facebook or any job board. "
        "The system combines Ugandan scam red-flag rules with a machine-learning classifier and explains its reasoning."
    )

    default = (
        "URGENT HIRING! Online data entry job. No experience needed. "
        "Pay a registration fee of UGX 50,000 to secure your slot. "
        "Send mobile money to 0771234567. Limited slots available!"
    )
    text = st.text_area("Job advert text", value=default, height=180)

    if st.button("Analyse advert", type="primary"):
        if not text.strip():
            st.warning("Paste an advert first.")
            return
        result = score_advert(text, scam_model)

        c1, c2, c3 = st.columns(3)
        c1.metric("Scam risk", f"{result.score:.0f}%", result.label)
        c2.metric("Rule-based score", f"{result.rule_score:.0f}%")
        c3.metric("ML probability", f"{result.ml_probability:.0f}%")

        st.markdown(
            f"<div style='background:{result.colour};padding:12px;border-radius:8px;color:white;"
            f"font-weight:600;font-size:18px'>{result.label} — {result.score:.0f}% scam risk</div>",
            unsafe_allow_html=True,
        )
        st.caption(
            "Risk bands: Low = 0–39%, Medium = 40–69%, High = 70–100%. "
            "This is advisory decision support — verify the employer through official channels before applying."
        )

        st.markdown("### Why was it flagged?")
        if result.flags:
            flag_df = pd.DataFrame(result.flags)
            st.dataframe(
                flag_df.rename(columns={"family": "Red flag", "phrase": "Matched phrase", "advice": "Advice"}),
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.write("No rule-based red flags were found.")

        if scam_model is not None:
            explanations = ml_explain(scam_model, text)
            if explanations:
                st.markdown("### ML contribution (words pushing toward 'scam')")
                exp_df = pd.DataFrame(explanations, columns=["word/phrase", "contribution"])
                exp_chart = (
                    alt.Chart(exp_df)
                    .mark_bar()
                    .encode(
                        x=alt.X("contribution:Q", title="Contribution"),
                        y=alt.Y("word/phrase:N", sort="-x", title=None),
                        color=alt.value("#cf222e"),
                        tooltip=["word/phrase", "contribution"],
                    )
                    .properties(height=max(120, len(exp_df) * 24))
                )
                st.altair_chart(exp_chart, use_container_width=True)

        st.markdown("### Apply safely")
        for tip in result.advice:
            st.markdown(f"- {tip}")


def render_about_tab():
    st.subheader("About JobMatch UG")
    st.markdown(
        """
**JobMatch UG** is an explainable web-based system for Ugandan youth that:

1. **Matches** a CV to curated Ugandan ICT job adverts using skill extraction and TF-IDF cosine similarity.
2. **Explains** each match with per-skill contributions and a ranked skill-gap learning path.
3. **Detects** potentially fraudulent job adverts through a hybrid of Ugandan red-flag rules and a machine-learning classifier, with human-readable justifications.

**Methodology:** Design Science Research (Peffers et al., 2007).
**Explainability:** SHapley-style skill contributions and transparent ML term weights (Lundberg & Lee, 2017).

> Decision support only. The system informs human judgement and never replaces it.
        """
    )
    st.info(
        "Data: curated public adverts from BrighterMonday Uganda and Fuzu Uganda. "
        "No sensitive student or personal records are processed."
    )


if __name__ == "__main__":
    main()
