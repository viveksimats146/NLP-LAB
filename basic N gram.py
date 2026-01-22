import random
text = "I love NLP and I love Python"
words = text.split()
bigrams = [(words[i], words[i+1]) for i in range(len(words)-1)]
current = random.choice(bigrams)[0]
sentence = current
for _ in range(5):
    choices = [b[1] for b in bigrams if b[0] == current]
    if not choices:
        break
    current = random.choice(choices)
    sentence += " " + current
print(sentence)
