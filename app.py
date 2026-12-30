import streamlit as st
import pandas as pd
from pathlib import Path
from resume_parser import extract_text
from screening import screen_resumes

st.set_page_config(page_title="AI Resume Screening Agent", page_icon="📄", layout="wide")
st.title("📄 AI-Powered Resume Screening Agent")
st.caption("Compare resumes with a job description, rank candidates, and export results.")

with st.sidebar:
    st.header("How it works")
    st.write("1. Add a job description.")
    st.write("2. Upload PDF, DOCX, or TXT resumes.")
    st.write("3. Run screening and review the ranked shortlist.")
    st.info("The first run downloads the local Sentence Transformers model. Internet access is needed once.")

jd_file = st.file_uploader("Upload job description (TXT)", type=["txt"], key="jd")
jd_text = st.text_area("Or paste the job description here", height=220,
                       placeholder="Paste the role, responsibilities, and required skills...")
if jd_file is not None:
    jd_text = jd_file.getvalue().decode("utf-8", errors="ignore")

resume_files = st.file_uploader(
    "Upload resumes (PDF, DOCX, TXT) — multiple files supported",
    type=["pdf", "docx", "txt"], accept_multiple_files=True
)

if st.button("Screen resumes", type="primary", disabled=not (jd_text.strip() and resume_files)):
    with st.spinner("Extracting resumes and calculating relevance scores..."):
        records = []
        errors = []
        for uploaded in resume_files:
            try:
                content = extract_text(uploaded.name, uploaded.getvalue())
                if not content.strip():
                    errors.append(f"{uploaded.name}: no readable text found")
                    continue
                records.append({"filename": uploaded.name, "text": content})
            except Exception as exc:
                errors.append(f"{uploaded.name}: {exc}")

        if records:
            try:
                results = screen_resumes(jd_text, records)
                st.session_state["screening_results"] = results
                st.session_state["screening_errors"] = errors
            except Exception as exc:
                st.error(f"Screening failed: {exc}")
        else:
            st.error("No readable resumes were found.")

if "screening_results" in st.session_state:
    results = st.session_state["screening_results"]
    errors = st.session_state.get("screening_errors", [])
    st.subheader("Ranked candidates")
    st.success(f"Screened {len(results)} resume(s).")
    if errors:
        with st.expander("Files that could not be processed"):
            for error in errors:
                st.write(f"- {error}")

    display = pd.DataFrame(results)
    st.dataframe(
        display[["rank", "candidate", "overall_score", "semantic_score",
                 "skill_match_score", "matched_skills", "missing_skills", "reasoning"]],
        use_container_width=True, hide_index=True
    )
    csv_bytes = display.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Download ranked results (CSV)", csv_bytes,
                       file_name="ranked_candidates.csv", mime="text/csv")

    st.caption("Scores are decision-support signals, not hiring decisions. Review original resumes and assess candidates consistently.")
