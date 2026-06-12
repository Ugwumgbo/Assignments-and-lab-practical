# lab2_ner_all.py
import nltk
from nltk import word_tokenize, pos_tag, ne_chunk
import re

# Read the cleaned sentences file
with open('cleaned_sentences.txt', 'r', encoding='utf-8') as file:
    content = file.read()

# Extract sentences
sentences = re.findall(r'\d+\.\s+\[\d+ words\]\s+(.*?)(?=\n\d+\.|\Z)', content, re.DOTALL)

print("="*80)
print("NAMED ENTITY RECOGNITION - ALL 10 SENTENCES")
print("="*80)

for i, sentence in enumerate(sentences, 1):
    print(f"\n--- SENTENCE {i} ---")
    print(f"Text: {sentence}")
    
    # NER
    words = word_tokenize(sentence)
    tagged = pos_tag(words)
    ner_tree = ne_chunk(tagged, binary=False)
    
    # Extract entities
    entities = []
    for subtree in ner_tree.subtrees():
        if subtree.label() != 'S':
            entity_words = [word for word, tag in subtree.leaves()]
            entity_name = ' '.join(entity_words)
            entity_type = subtree.label()
            entities.append((entity_name, entity_type))
    
    if entities:
        print("\nNamed Entities Found:")
        for entity, etype in entities:
            print(f"  • {entity} ({etype})")
    else:
        print("\n  No named entities found")
    
    print("-" * 40)

print("\n✓ Analysis complete for all 10 sentences")