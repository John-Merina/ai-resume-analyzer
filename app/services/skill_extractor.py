import spacy

nlp = spacy.load("en_core_web_sm")

SKILLS_DB = ["python", "fastapi", "sql", "machine learning", "docker", "react"]

def extract_skills(text):
    text = text.lower()
    found_skills = [skill for skill in SKILLS_DB if skill in text]
    return found_skills
