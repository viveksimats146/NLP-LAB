import nltk
grammar = nltk.CFG.fromstring("""
S -> NP VP
NP -> 'She'
VP -> 'eats'
""")
parser = nltk.EarleyChartParser(grammar)
sentence = ["She", "eats"]
for tree in parser.parse(sentence):
    print(tree)
