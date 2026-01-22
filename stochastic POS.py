import random
words = ["dog", "run", "blue"]
tags = ["NN", "VB", "JJ"]
for w in words:
    print(w, random.choice(tags))
