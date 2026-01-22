from nltk.wsd import lesk
sentence = "I went to the bank to deposit money"
sense = lesk(sentence.split(), "bank")
print(sense, sense.definition())
