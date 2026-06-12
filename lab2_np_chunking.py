# lab2_np_chunking.py
import nltk
from nltk import pos_tag, word_tokenize
from nltk.chunk import RegexpParser

# 10 cleaned sentences
sentences = [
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

# Define different tag patterns to test
tag_patterns = {
    "Pattern 1 (Basic)": "NP: {<DT>?<JJ>*<NN.*>+}",
    
    "Pattern 2 (With proper nouns)": "NP: {<DT>?<JJ>*<NN.*>+|<NNP>+}",
    
    "Pattern 3 (With possessives)": "NP: {<PRP$>?<DT>?<JJ>*<NN.*>+}",
    
    "Pattern 4 (Comprehensive)": """
        NP: {<DT|PRP$>?<JJ.*>*<NN.*>+}          # Nouns with determiners/adjectives
        NP: {<NNP>+}                             # Proper noun sequences
        NP: {<CD>*<NN.*>+}                        # Numbers with nouns
    """,
    
    "Pattern 5 (With prepositional phrases)": """
        NP: {<DT|PRP$>?<JJ.*>*<NN.*>+}
        NP: {<NP><IN><NP>}
    """
}

# Test each pattern on all sentences
for pattern_name, grammar in tag_patterns.items():
    print(f"\n{'='*80}")
    print(f"TESTING: {pattern_name}")
    print(f"Grammar: {grammar}")
    print(f"{'='*80}")
    
    chunker = RegexpParser(grammar)
    
    for i, sentence in enumerate(sentences, 1):
        print(f"\n--- Sentence {i} ---")
        print(f"Text: {sentence[:80]}...")
        
        # Tokenize and tag
        words = word_tokenize(sentence)
        tagged = pos_tag(words)
        
        # Parse
        tree = chunker.parse(tagged)
        
        # Extract noun phrases
        noun_phrases = []
        for subtree in tree.subtrees():
            if subtree.label() == 'NP':
                np_words = [word for word, tag in subtree.leaves()]
                noun_phrases.append(' '.join(np_words))
        
        print(f"Noun Phrases found: {noun_phrases}")