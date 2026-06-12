# -*- coding: utf-8 -*-
"""
Created on Thu Mar 19 16:27:05 2026

@author: DELL
"""

# lab2_relation_extraction.py
import re
import nltk
from nltk import word_tokenize, pos_tag, ne_chunk
from nltk.sem import extract_rels
from nltk.sem import rel
from nltk.chunk import conlltags2tree, tree2conlltags

# Your sentences that contain relationships
sentences = [
    "Under Biden, Congress passed a law to expand the nation's electric vehicle charging network.",
    "Van Weel said he recognised that the Netherlands needed to increase its defence spending.",
    "People continue to return to Gaza via the Rafah opening.",
    "Details of the case against Murrell were seen by BBC News.",
    "The student-led National Citizen Party joined forces with Jamaat to contest this election."
]

# Pattern to find 'in', 'with', 'via' relationships
relation_patterns = [
    (r'.*\bin\b(?!\b.+ing)', 'in'),
    (r'.*\bwith\b', 'with'),
    (r'.*\bvia\b', 'via'),
    (r'.*\bagainst\b', 'against'),
    (r'.*\bby\b', 'by')
]

print("="*80)
print("RELATION EXTRACTION RESULTS")
print("="*80)

for sentence in sentences:
    print(f"\nSentence: {sentence}")
    
    # Tokenize, tag, and NER
    words = word_tokenize(sentence)
    tagged = pos_tag(words)
    entities = ne_chunk(tagged)
    
    # Extract relations for each pattern
    for pattern, rel_name in relation_patterns:
        try:
            # This finds relations between PERSON/ORG and LOC/GPE
            rels = list(extract_rels('.*', '.*', entities, pattern=re.compile(pattern)))
            
            if rels:
                print(f"\nRelations found ({rel_name}):")
                for rel_tuple in rels:
                    # Format like the example in the lab
                    print(f"  [{rel_tuple[0][0]}: '{rel_tuple[0][1]}'] '{rel_tuple[2]}' [{rel_tuple[1][0]}: '{rel_tuple[1][1]}']")
        except:
            pass

print("\n✓ Relation extraction complete")