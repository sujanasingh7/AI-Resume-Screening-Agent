# AI-Powered Resume Screening Agent

A beginner-friendly resume screening tool built for the Rooman 24-Hour AI Agent Challenge. It compares multiple resumes with a job description, ranks candidates, explains detected skill matches, and exports a CSV report
## 🚀 Live Demo

**Try the AI Resume Screening Agent here:**

[Open Live Application](https://ai-resume-screening-sssrhhh.streamlit.app/)

## Features
- Upload multiple PDF, DOCX, or TXT resumes.
- Paste or upload a TXT job description.
- Semantic similarity using `all-MiniLM-L6-v2` from Sentence Transformers.
- Transparent skill matching using an editable keyword list.
- Weighted score: 70% semantic similarity + 30% detected skill coverage.
- Ranked results with matched skills, missing skills, and a short explanation.
- CSV export.

## Requirements
- Python 3.10 or newer
- Internet access for the first run to download the embedding model

## Setup

```bash
python -m venv .venv
```

Activate the environment:

**Windows**
```bash
.venv\Scripts\activate
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

Install packages:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
streamlit run app.py
```

The app opens in your browser. Paste a job description, upload resumes, and click **Screen resumes**.

## Project structure

```text
app.py              Streamlit user interface
resume_parser.py    PDF/DOCX/TXT text extraction
screening.py        NLP similarity, skill matching, ranking
sample_data/        Synthetic example job description and resumes
outputs/            Folder for locally saved reports (CSV downloads are provided in the UI)
```

## Scoring approach
1. Encode the job description and each resume using the `all-MiniLM-L6-v2` sentence embedding model.
2. Calculate cosine similarity between each resume and the job description.
3. Detect skills from a transparent keyword list in `screening.py`.
4. Calculate skill coverage = matched detected JD skills / detected JD skills.
5. Overall score = 70% semantic similarity + 30% skill coverage.

The skill list and weights are baseline choices for this prototype, not a validated hiring model. Adjust them for a specific role and evaluate against a labelled dataset before using operationally.

## Sample data
The `sample_data` folder contains a sample job description and synthetic TXT resumes for local testing. They are fictional examples.

## Limitations and tradeoffs
- Scanned/image-only PDFs may not yield text; OCR is not included.
- Skill matching is keyword-based and may miss synonyms or infer a match from a keyword appearing in an unrelated context.
- Experience and education are not yet extracted into dedicated structured fields.
- Semantic similarity is not a measure of candidate quality and can reflect wording differences.
- The tool should support human review, not automatically reject or select candidates.
- The local embedding model is downloaded on first use and requires internet access initially.

## Responsible use
Use job-related, consistently applied criteria. Do not score or infer protected characteristics. A human reviewer must inspect original resumes and make all hiring decisions.

## Challenge submission checklist
- [ ] Commit source code during the challenge window.
- [ ] Test with at least 10 resumes.
- [ ] Include sample input/output evidence.
- [ ] Verify setup from a clean Python environment.
- [ ] Add your public GitHub repository URL to the challenge page.
