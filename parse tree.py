import nltk
grammar = nltk.CFG.fromstring("""
S -> NP VP
NP -> 'I'
VP -> 'run'
""")
parser = nltk.ChartParser(grammar)
sentence = ["I", "run"]
for tree in parser.parse(sentence):
    tree.pretty_print()
