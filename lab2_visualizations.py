# lab2_visualizations_save.py
import nltk
from nltk import pos_tag, word_tokenize
from nltk.chunk import RegexpParser
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Your best performing pattern
grammar = r"""
    NP: {<DT|PRP$>?<JJ.*>*<NN.*>+}          # Basic noun phrases
    NP: {<NNP>+}                             # Proper noun sequences
    NP: {<PRP>}                               # Personal pronouns
    NP: {<CD>+<.*>?}                           # Numbers + units
    NP: {<NP><IN><NP>}                          # Prepositional phrases
"""

chunker = RegexpParser(grammar)

# Use 3 different sentences
sentences = [
    "In recent years, climate policy in the US has swung wildly depending on who is occupying the White House.",
    "Details of the case against Murrell, the estranged husband of former first minister Nicola Sturgeon, are contained in a copy of an indictment seen by BBC News.",
    "But he was just 5lb 7oz (2.59kg) when he was born and had dropped down to 4lb 11oz (2.12kg) in the days that followed."
]

for i, sentence in enumerate(sentences, 1):
    print(f"\nProcessing Sentence {i}...")
    
    # Tokenize and tag
    words = word_tokenize(sentence)
    tagged = pos_tag(words)
    
    # Parse
    tree = chunker.parse(tagged)
    
    # Save tree as text file
    with open(f'tree_sentence_{i}.txt', 'w', encoding='utf-8') as f:
        f.write(f"Sentence {i}: {sentence}\n\n")
        f.write(str(tree))
    
    print(f"✓ Tree saved to tree_sentence_{i}.txt")
    
    # Create a simple text representation for the report
    print(f"\nTree structure for Sentence {i}:")
    print(tree)
    print("-" * 50)

print("\nAll visualizations saved as text files.")