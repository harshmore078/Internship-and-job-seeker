import re
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def read_pdf(file):
    """Return all text from a PDF in lowercase."""
    return " ".join(page.extract_text() or "" for page in PdfReader(file).pages).lower()


def all_skills(jobs):
    """Skill list = every skill mentioned in the jobs CSV."""
    return sorted({s for row in jobs["skills"] for s in row.split(";")})


def extract_skills(text, skills):
    """Find known skills in the text (whole words only)."""
    text = " ".join(text.split())  # remove line breaks and extra spaces
    return [s for s in skills
            if re.search(rf"(?<!\w){re.escape(s)}(?!\w)", text)]


def recommend(my_skills, jobs, top=5):
    """Rank jobs by TF-IDF + cosine similarity of skills."""
    job_skills = [row.split(";") for row in jobs["skills"]]
    # each skill is one token, so "machine learning" is not split
    vectorizer = TfidfVectorizer(analyzer=lambda tokens: tokens)
    job_vectors = vectorizer.fit_transform(job_skills)
    my_vector = vectorizer.transform([my_skills])

    result = jobs.copy()
    result["match"] = (cosine_similarity(my_vector, job_vectors)[0] * 100).round(1)
    result["missing"] = [", ".join(s for s in js if s not in my_skills)
                         for js in job_skills]
    result = result[result["match"] > 0]
    return result.sort_values("match", ascending=False).head(top)
