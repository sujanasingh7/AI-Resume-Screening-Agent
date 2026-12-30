import re
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Keep the skill list transparent and easy to extend for different job families.
SKILLS = [
    "python", "java", "sql", "mysql", "postgresql", "mongodb", "pandas",
    "numpy", "scikit-learn", "machine learning", "deep learning",
    "artificial intelligence", "data analysis", "data analytics", "power bi",
    "tableau", "excel", "statistics", "nlp", "tensorflow", "pytorch",
    "html", "css", "javascript", "react", "node.js", "flask", "django",
    "fastapi", "streamlit", "git", "github", "docker", "aws", "azure",
    "communication", "problem solving", "data visualization"
]

_MODEL = None

def get_model():
    global _MODEL
    if _MODEL is None:
        _MODEL = SentenceTransformer("all-MiniLM-L6-v2")
    return _MODEL

def find_skills(text: str):
    lower = text.lower()
    found = []
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, lower):
            found.append(skill)
    return sorted(set(found))

def screen_resumes(job_description: str, resumes: list[dict]) -> list[dict]:
    model = get_model()
    jd_embedding = model.encode([job_description], normalize_embeddings=True)
    resume_texts = [item["text"] for item in resumes]
    resume_embeddings = model.encode(resume_texts, normalize_embeddings=True)
    semantic_scores = cosine_similarity(resume_embeddings, jd_embedding).flatten()

    required_skills = find_skills(job_description)
    results = []
    for item, semantic in zip(resumes, semantic_scores):
        resume_skills = find_skills(item["text"])
        matched = sorted(set(required_skills) & set(resume_skills))
        missing = sorted(set(required_skills) - set(resume_skills))
        skill_score = len(matched) / len(required_skills) if required_skills else 0.0
        semantic_score = max(0.0, min(1.0, float(semantic)))
        overall = (0.70 * semantic_score + 0.30 * skill_score) * 100

        if required_skills:
            reasoning = (
                f"Matched {len(matched)} of {len(required_skills)} detected job-description skills; "
                f"semantic relevance was {semantic_score * 100:.1f}%."
            )
        else:
            reasoning = (
                f"Semantic relevance was {semantic_score * 100:.1f}%. "
                "No skills from the built-in skill list were detected in the job description."
            )

        results.append({
            "candidate": item["filename"],
            "overall_score": round(overall, 2),
            "semantic_score": round(semantic_score * 100, 2),
            "skill_match_score": round(skill_score * 100, 2),
            "matched_skills": ", ".join(matched) if matched else "None detected",
            "missing_skills": ", ".join(missing) if missing else "None detected",
            "reasoning": reasoning,
        })

    results.sort(key=lambda row: row["overall_score"], reverse=True)
    for index, row in enumerate(results, start=1):
        row["rank"] = index
    return results
