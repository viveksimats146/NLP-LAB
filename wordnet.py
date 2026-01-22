from nltk.corpus import wordnet
syns = wordnet.synsets("bank")
for s in syns:
    print(s.definition())
