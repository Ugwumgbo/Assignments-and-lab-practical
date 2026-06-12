
# step2_extract_sentences.py
import re

# Read the file
with open('cleaned_sentences.txt', 'r', encoding='utf-8') as file:
    content = file.read()

# Extract just the sentence text using regex
# This pattern finds the text after the word count and before the next number
sentences = re.findall(r'\d+\.\s+\[\d+ words\]\s+(.*?)(?=\n\d+\.|\Z)', content, re.DOTALL)

print("EXTRACTED SENTENCES:")
print("="*50)
for i, sentence in enumerate(sentences, 1):
    print(f"{i}. {sentence}")
