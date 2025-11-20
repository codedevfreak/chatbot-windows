import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Pastikan resource NLTK di-download saat setup (lihat langkah 7)
def text_similarity(user_text, patterns):
    corpus = [user_text] + patterns
    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform(corpus)
    sim = cosine_similarity(tfidf[0:1], tfidf[1:])
    return sim[0]
