import spacy
nlp=spacy.load("en_core_web_sm")
sentence="the cat on the roof ,purning softly,which belongs to my neighbour ,caught a mouse."
doc=nlp(sentence)

for token in doc:
    print(f"token:{token.text},lemma{token.lemma_},POS:{token.pos_}")

prepositional_phrases=[chunk.text for chunk in doc.noun_chunks
                       if "on" in [token.text for token in chunk]]
print("\n prepositional phrases:",prepositional_phrases)

gerundive_phrases=[chunk.text for chunk in doc.noun_chunks
                   if "ing"in [token.text[-3:] for token in chunk]]
print("\n gerundive phrases:",gerundive_phrases)

infinitive_clauses=[token.text for token in doc if token.dep_=="xcomp"]
print("\n non-finite clauses (infinitive clauses):",infinitive_clauses)

relative_clauses=[token.text for token in doc if token.dep_=="relcl"]
print("\n relative clauses:",relative_clauses)
