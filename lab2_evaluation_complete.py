
# lab2_evaluation_complete.py
import nltk
from nltk import pos_tag, word_tokenize
from nltk.chunk import RegexpParser
import matplotlib.pyplot as plt
from tabulate import tabulate

# Your 10 sentences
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

# Original pattern (Pattern 5 from before)
original_grammar = r"""
    NP: {<DT|PRP$>?<JJ.*>*<NN.*>+}          # Basic noun phrases
    NP: {<NNP>+}                             # Proper noun sequences
    NP: {<NP><IN><NP>}                        # Noun phrases with prepositions
"""

# Improved pattern (fixes pronouns and measurements)
improved_grammar = r"""
    NP: {<DT|PRP$>?<JJ.*>*<NN.*>+}          # Basic noun phrases
    NP: {<PRP>}                               # Personal pronouns (I, he, she, etc.)
    NP: {<CD>+<.*>?}                           # Numbers + anything (for measurements)
    NP: {<NNP>+}                               # Proper nouns
    NP: {<NP><IN><NP>}                          # Prepositional phrases
"""

# Manual ground truth for each sentence
# This is what you determine as the CORRECT noun phrases
ground_truth = {
    1: ['recent years', 'climate policy', 'the US', 'the White House', 'climate policy in the US'],
    2: ['Details', 'the case', 'Murrell', 'the estranged husband', 'former first minister Nicola Sturgeon', 'a copy', 'an indictment', 'BBC News', 'the case against Murrell', 'a copy of an indictment'],
    3: ['the result', 'the people', 'Bangladesh', 'institutional politics', 'the turbulence', 'any sort', 'ideological shift', 'the student-led National Citizen Party', 'forces', 'Jamaat', 'this election', 'the people of Bangladesh', 'any sort of ideological shift', 'forces with Jamaat'],
    4: ['This five-part series', 'the weight loss drug revolution', 'the meteoric rise', 'the pharmaceutical companies', 'the meteoric rise of the pharmaceutical companies'],
    5: ['gentle parenting', 'Kelly', 'real life', 'anything', 'gentle parenting looked natural and easy online'],  # Note: 'he' is a pronoun
    6: ['he', '5lb 7oz (2.59kg)', '4lb 11oz (2.12kg)', 'the days'],  # Pronouns and measurements
    7: ['Biden', 'Congress', 'a law', 'the nation', 'electric vehicle charging network', 'tax incentives', 'the cost', 'EVs', 'any provisions', 'buyers', 'the cost of EVs'],
    8: ['A Palestinian youth', 'several cars', 'Jewish settlers', 'the Palestinian village', 'Telfit', 'south', 'the Israeli-occupied West Bank city', 'Nablus', 'February 13, 2026', 'the Palestinian village of Telfit', 'south of the Israeli-occupied West Bank city'],
    9: ['Van Weel', 'the Netherlands', 'own security', 'his country', 'a big sacrifice', 'defence spending', 'step up'],
    10: ['People', 'Gaza', 'the Rafah opening', 'a cancer patient', 'Egypt', 'two years', 'Gaza via the Rafah opening']
}

def evaluate_chunker(grammar, grammar_name):
    """Evaluate chunker performance"""
    chunker = RegexpParser(grammar)
    
    results = []
    total_correct = 0
    total_found = 0
    total_ground = 0
    
    print(f"\n{'='*80}")
    print(f"EVALUATION: {grammar_name}")
    print(f"{'='*80}")
    
    for i, sentence in enumerate(sentences, 1):
        words = word_tokenize(sentence)
        tagged = pos_tag(words)
        tree = chunker.parse(tagged)
        
        # Extract found NPs
        found_nps = []
        for subtree in tree.subtrees():
            if subtree.label() == 'NP':
                np_words = [word for word, tag in subtree.leaves()]
                found_nps.append(' '.join(np_words))
        
        # Get ground truth for this sentence
        correct_nps = ground_truth[i]
        
        # Find matches
        matches = [np for np in found_nps if np in correct_nps]
        false_positives = [np for np in found_nps if np not in correct_nps]
        false_negatives = [np for np in correct_nps if np not in found_nps]
        
        # Update totals
        total_correct += len(matches)
        total_found += len(found_nps)
        total_ground += len(correct_nps)
        
        # Calculate accuracy for this sentence
        precision = len(matches)/len(found_nps) if found_nps else 0
        recall = len(matches)/len(correct_nps) if correct_nps else 0
        f1 = 2 * (precision * recall)/(precision + recall) if (precision + recall) > 0 else 0
        
        results.append({
            'sentence': i,
            'found': len(found_nps),
            'correct': len(matches),
            'false_pos': len(false_positives),
            'false_neg': len(false_negatives),
            'precision': round(precision, 3),
            'recall': round(recall, 3),
            'f1': round(f1, 3),
            'examples_fp': false_positives[:3],  # First 3 false positives
            'examples_fn': false_negatives[:3]   # First 3 false negatives
        })
        
        print(f"\n--- Sentence {i} ---")
        print(f"Found NPs: {found_nps}")
        print(f"Correct NPs: {correct_nps}")
        print(f"✓ Matches: {matches}")
        print(f"✗ False Positives: {false_positives}")
        print(f"✗ False Negatives: {false_negatives}")
        print(f"Precision: {precision:.3f}, Recall: {recall:.3f}, F1: {f1:.3f}")
    
    # Overall metrics
    overall_precision = total_correct/total_found if total_found else 0
    overall_recall = total_correct/total_ground if total_ground else 0
    overall_f1 = 2 * (overall_precision * overall_recall)/(overall_precision + overall_recall) if (overall_precision + overall_recall) > 0 else 0
    
    print(f"\n{'='*80}")
    print(f"OVERALL RESULTS - {grammar_name}")
    print(f"{'='*80}")
    print(f"Total NPs found: {total_found}")
    print(f"Total correct: {total_correct}")
    print(f"Overall Precision: {overall_precision:.3f}")
    print(f"Overall Recall: {overall_recall:.3f}")
    print(f"Overall F1 Score: {overall_f1:.3f}")
    
    return results, overall_precision, overall_recall, overall_f1

# Evaluate both patterns
print("\n" + "="*80)
print("NP CHUNKING EVALUATION - COMPARING PATTERNS")
print("="*80)

print("\n📊 EVALUATING ORIGINAL PATTERN...")
original_results, orig_prec, orig_rec, orig_f1 = evaluate_chunker(original_grammar, "ORIGINAL PATTERN")

print("\n📊 EVALUATING IMPROVED PATTERN...")
improved_results, imp_prec, imp_rec, imp_f1 = evaluate_chunker(improved_grammar, "IMPROVED PATTERN (with pronouns & measurements)")

# Create comparison table
print("\n" + "="*80)
print("SUMMARY COMPARISON TABLE")
print("="*80)

comparison_data = []
for i in range(10):
    comparison_data.append([
        i+1,
        original_results[i]['precision'],
        original_results[i]['recall'],
        original_results[i]['f1'],
        improved_results[i]['precision'],
        improved_results[i]['recall'],
        improved_results[i]['f1']
    ])

headers = ["Sent", "Orig Prec", "Orig Rec", "Orig F1", "Imp Prec", "Imp Rec", "Imp F1"]
print(tabulate(comparison_data, headers=headers, floatfmt=".3f"))

print(f"\n{'='*80}")
print("OVERALL COMPARISON")
print(f"{'='*80}")
print(f"Original Pattern   - Precision: {orig_prec:.3f}, Recall: {orig_rec:.3f}, F1: {orig_f1:.3f}")
print(f"Improved Pattern   - Precision: {imp_prec:.3f}, Recall: {imp_rec:.3f}, F1: {imp_f1:.3f}")
print(f"\nIMPROVEMENT:")
print(f"  Precision: +{imp_prec - orig_prec:.3f}")
print(f"  Recall:    +{imp_rec - orig_rec:.3f}")
print(f"  F1 Score:  +{imp_f1 - orig_f1:.3f}")

# Save results to file
with open('evaluation_results.txt', 'w', encoding='utf-8') as f:
    f.write("="*80 + "\n")
    f.write("NP CHUNKING EVALUATION RESULTS\n")
    f.write("="*80 + "\n\n")
    
    f.write("GROUND TRUTH (Correct Noun Phrases):\n")
    for i in range(1, 11):
        f.write(f"\nSentence {i}:\n")
        for np in ground_truth[i]:
            f.write(f"  - {np}\n")
    
    f.write("\n" + "="*80 + "\n")
    f.write("COMPARISON TABLE\n")
    f.write("="*80 + "\n")
    f.write(tabulate(comparison_data, headers=headers, floatfmt=".3f"))
    
    f.write("\n\n" + "="*80 + "\n")
    f.write("DISCUSSION POINTS\n")
    f.write("="*80 + "\n")
    f.write("1. The original pattern missed pronouns (he, she, etc.) which function as NPs\n")
    f.write("2. Measurements (5lb 7oz) were not recognized as NPs\n")
    f.write("3. The improved pattern added rules for pronouns and numbers\n")
    f.write(f"4. Overall F1 score improved from {orig_f1:.3f} to {imp_f1:.3f}\n")

print("\n✓ Results saved to 'evaluation_results.txt'")