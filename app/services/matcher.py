from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

jobs = [
    "Python backend developer with FastAPI and SQL",
    "Machine learning engineer with Python and TensorFlow",
    "Frontend developer with React and JavaScript"
]

def match_jobs(resume_text):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume_text] + jobs)
    
    scores = cosine_similarity(vectors[0:1], vectors[1:])[0]
    return dict(zip(jobs, scores))
