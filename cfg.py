import nltk
from nltk import CFG

# Define grammar correctly
grammar = CFG.fromstring("""
S -> NP VP
NP -> Det N
VP -> V NP
Det -> 'the' | 'a'
N -> 'cat' | 'dog' | 'house'
V -> 'chased' | 'saw'
""")

# Create parser
parser = nltk.ChartParser(grammar)

# Sentence to parse
sentence = "the cat chased a dog"
tokens = sentence.split()

# Parse and display trees
for tree in parser.parse(tokens):
    tree.pretty_print()
