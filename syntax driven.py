import nltk

# Download required resources
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger_eng')

sentence = "The cat eats fish"

tokens = nltk.word_tokenize(sentence)
tags = nltk.pos_tag(tokens)

nouns = [w for w, t in tags if t.startswith("NN")]

print("Nouns:", nouns)
