import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skills import skills_list


# ---------- TEXT CLEANING ----------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)  # remove symbols
    text = re.sub(r'\s+', ' ', text).strip()  # remove extra spaces
    return text


# ---------- MATCH SCORE ----------
def calculate_match(resume, job_description):
    resume = clean_text(resume)
    job_description = clean_text(job_description)

    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))

    tfidf_matrix = vectorizer.fit_transform([resume, job_description])

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return round(similarity[0][0] * 100, 2)


# ---------- EXTRACT SKILLS ----------
def extract_skills(text):
    text = clean_text(text)
    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return found_skills


# ---------- MISSING SKILLS ----------
def find_missing_skills(resume, job_description):
    resume_skills = set(extract_skills(resume))
    job_skills = set(extract_skills(job_description))

    missing = job_skills - resume_skills
    return list(missing)


# ---------- PRESENT SKILLS ----------
def find_present_skills(resume, job_description):
    resume_skills = set(extract_skills(resume))
    job_skills = set(extract_skills(job_description))

    present = resume_skills & job_skills
    return list(present)