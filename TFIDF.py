from sklearn.feature_extraction.text import TfidfVectorizer
docs = ["I love NLP", "NLP is easy", "I love Python"]
vectorizer = TfidfVectorizer()
tfidf = vectorizer.fit_transform(docs)
print(tfidf.toarray())
