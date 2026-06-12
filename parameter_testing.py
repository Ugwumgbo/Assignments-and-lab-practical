import os
import re
import string
from gensim.models import Word2Vec

# ============================================================
# STEP 1: LOAD THE CORPUS (same as before)
# ============================================================

folder_path = r"C:\Users\DELL\Desktop\Bangor assignments\NLP assignment Bangor_files\NLP_bangor\viral_text_19th_century"

data = []
filenames = []

for filename in os.listdir(folder_path):
    if filename.endswith(".txt"):
        filepath = os.path.join(folder_path, filename)
        with open(filepath, 'r', encoding='utf-8') as file:
            text = file.read()
            data.append(text)
            filenames.append(filename)

print(f"Successfully loaded {len(data)} recipe files")

# ============================================================
# STEP 2: CLEAN THE TEXT
# ============================================================

def clean_text(text):
    """Clean and tokenize text for word2vec training"""
    # Convert to lowercase
    text = text.lower()
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    # Remove digits
    text = re.sub(r'\d+', '', text)
    # Split into words
    words = text.split()
    return words

# Clean the corpus
data_clean = [clean_text(doc) for doc in data]
print(f"Cleaned {len(data_clean)} documents")

# ============================================================
# STEP 3: TRAIN MODELS WITH DIFFERENT PARAMETERS
# ============================================================

print("\n" + "="*80)
print("PART A.4: TESTING DIFFERENT WORD2VEC PARAMETERS")
print("="*80)

configs = [
    {"name": "Config 1 (Default)", "min_count": 5, "window": 5, "vector_size": 100, "epochs": 10, "sg": 0},
    {"name": "Config 2 (Skip-gram)", "min_count": 5, "window": 5, "vector_size": 100, "epochs": 10, "sg": 1},
    {"name": "Config 3 (Larger window)", "min_count": 5, "window": 10, "vector_size": 100, "epochs": 10, "sg": 0},
    {"name": "Config 4 (More epochs)", "min_count": 5, "window": 5, "vector_size": 100, "epochs": 50, "sg": 0},
    {"name": "Config 5 (Larger vectors)", "min_count": 5, "window": 5, "vector_size": 300, "epochs": 10, "sg": 0},
    {"name": "Config 6 (Higher min_count)", "min_count": 10, "window": 5, "vector_size": 100, "epochs": 10, "sg": 0},
]

models = {}

for config in configs:
    print(f"\nTraining {config['name']}...")
    model = Word2Vec(
        sentences=data_clean,
        min_count=config["min_count"],
        window=config["window"],
        vector_size=config["vector_size"],
        epochs=config["epochs"],
        sg=config["sg"]
    )
    models[config["name"]] = model
    print(f"  Vocabulary size: {len(model.wv)}")

# ============================================================
# STEP 4: COMPARE RESULTS FOR WORD "milk"
# ============================================================

print("\n" + "="*80)
print("COMPARING SIMILAR WORDS TO 'MILK' ACROSS CONFIGURATIONS")
print("="*80)

test_word = "milk"

for name, model in models.items():
    if test_word in model.wv:
        similar = model.wv.most_similar(test_word, topn=5)
        print(f"\n{name}:")
        for word, score in similar:
            print(f"    {word}: {score:.4f}")
    else:
        print(f"\n{name}: '{test_word}' not in vocabulary")

# ============================================================
# STEP 5: SUMMARY TABLE
# ============================================================

print("\n" + "="*80)
print("SUMMARY TABLE: VOCABULARY SIZE BY CONFIGURATION")
print("="*80)
print(f"{'Configuration':<30} {'Vocabulary Size':<20}")
print("-"*50)
for name, model in models.items():
    print(f"{name:<30} {len(model.wv):<20}")