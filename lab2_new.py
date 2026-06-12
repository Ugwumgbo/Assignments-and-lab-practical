# -*- coding: utf-8 -*-
"""
Created on Mon Mar 16 12:51:09 2026

@author: DELL
"""

import nltk
import ssl
import random

# SSL workaround from the lab document
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

# Download required NLTK data
print("Downloading required NLTK data...")
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
nltk.download('maxent_ne_chunker')
nltk.download('words')
print("Downloads complete!\n")

# Read my corpus file
with open('News corpus.txt', 'r', encoding='utf-8') as file:
    text = file.read()
print("Successfully read News corpus.txt")

# Split into sentences
all_sentences = nltk.sent_tokenize(text)
print(f"Total sentences in corpus: {len(all_sentences)}")

# Filter for sentences with at least 15 words
long_sentences = []
for sent in all_sentences:
    words = nltk.word_tokenize(sent)
    if len(words) >= 15:
        long_sentences.append(sent)

print(f"Sentences with 15+ words: {len(long_sentences)}")

# Randomly select 10 sentences
random.seed(42)
selected = random.sample(long_sentences, min(10, len(long_sentences)))

print("\n" + "="*80)
print("SELECTED 10 SENTENCES FOR ANALYSIS")
print("="*80)
for i, sent in enumerate(selected, 1):
    word_count = len(nltk.word_tokenize(sent))
    print(f"\n{i}. [{word_count} words] {sent[:100]}..." if len(sent) > 100 else f"\n{i}. [{word_count} words] {sent}")

# Save to file
with open('selected_sentences.txt', 'w', encoding='utf-8') as f:
    f.write("SELECTED 10 SENTENCES FOR LAB 2\n")
    f.write("="*50 + "\n\n")
    for i, sent in enumerate(selected, 1):
        f.write(f"{i}. {sent}\n\n")

print("\nSelected sentences saved to 'selected_sentences.txt'")