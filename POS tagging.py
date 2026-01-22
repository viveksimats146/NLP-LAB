import nltk
sentence = "The quick brown fox jumps"
tokens = nltk.word_tokenize(sentence)
tags = nltk.pos_tag(tokens)
print(tags)
