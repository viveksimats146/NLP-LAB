def check_agreement(subject, verb):
    if subject == "He" and verb.endswith("s"):
        return "Correct"
    else:
        return "Incorrect"

print(check_agreement("He", "runs"))
