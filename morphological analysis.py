import nltk
from nltk.stem import WordNetLemmatizer
lemmatizer = WordNetLemmatizer()
words = ["running", "cars", "better"]
for w in words:
    print(w, "→", lemmatizer.lemmatize(w))
