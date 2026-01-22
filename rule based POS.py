def rule_pos(word):
    if word.endswith("ing"):
        return "VBG"
    elif word.endswith("ed"):
        return "VBD"
    else:
        return "NN"
words = ["playing", "walked", "dog"]
for w in words:
    print(w, rule_pos(w))
