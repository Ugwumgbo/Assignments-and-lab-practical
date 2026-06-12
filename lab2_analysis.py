# clean_and_save_sentences.py
import nltk
import re
from nltk import word_tokenize

# Read the original selected sentences
with open('selected_sentences.txt', 'r', encoding='utf-8') as file:
    content = file.read()

# Extract sentences using regex pattern
# This finds sentences that start with numbers followed by a period
raw_sentences = re.findall(r'\d+\.\s+\[.*?\](.*?)(?=\n\d+\.|\Z)', content, re.DOTALL)

# Clean each sentence
cleaned_sentences = []
for sent in raw_sentences:
    # Remove extra whitespace and newlines
    sent = ' '.join(sent.split())
    
    # Remove metadata lines that start with "Image source", "Click here", etc.
    if not any(x in sent for x in ['Image source', 'Click here', 'Photo by', '1h ago']):
        if len(sent) > 10:  # Make sure it's a real sentence
            cleaned_sentences.append(sent)

if len(cleaned_sentences) < 10:
    print("Regex extraction produced fewer than 10 sentences. Using manual list.")
    cleaned_sentences = [
        "In recent years, climate policy in the US has swung wildly depending on who is occupying the White House.",
        "Details of the case against Murrell, the estranged husband of former first minister Nicola Sturgeon, are contained in a copy of an indictment seen by BBC News.",
        "Ultimately, the result indicates that the people of Bangladesh have chosen to revert to institutional politics following the turbulence of 2024 rather than embrace any sort of ideological shift as represented by the student-led National Citizen Party, which joined forces with Jamaat to contest this election.",
        "This five-part series explores the weight loss drug revolution and the meteoric rise of the pharmaceutical companies that manufacture them.",
        "Although gentle parenting looked natural and easy online, Kelly says in real life it was anything but.",
        "But he was just 5lb 7oz (2.59kg) when he was born and had dropped down to 4lb 11oz (2.12kg) in the days that followed.",
        "Under Biden, Congress passed a law to expand the nation's electric vehicle charging network and created tax incentives to lower the cost of EVs, but it did not include any provisions forcing buyers to purchase them.",
        "A Palestinian youth inspects one of several cars vandalised by Jewish settlers, who entered the Palestinian village of Telfit, south of the Israeli-occupied West Bank city of Nablus on February 13, 2026.",
        "Van Weel said he recognised that the Netherlands needed to 'step up' when it came to its own security but that his country was making a 'big sacrifice' to increase its defence spending.",
        "People continue to return to Gaza via the Rafah opening, including a cancer patient stuck in Egypt for two years."
    ]

# Save cleaned sentences
with open('cleaned_sentences.txt', 'w', encoding='utf-8') as file:
    file.write("CLEANED 10 SENTENCES FOR LAB 2\n")
    file.write("="*50 + "\n\n")
    
    for i, sentence in enumerate(cleaned_sentences[:10], 1):  # Take first 10
        word_count = len(word_tokenize(sentence))
        file.write(f"{i}. [{word_count} words] {sentence}\n\n")

print(f"✓ Cleaned and saved {len(cleaned_sentences[:10])} sentences to 'cleaned_sentences.txt'")
print("\nSentences saved:")
for i, sent in enumerate(cleaned_sentences[:10], 1):
    print(f"{i}. {sent[:80]}...")