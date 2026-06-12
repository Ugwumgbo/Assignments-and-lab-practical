# step1_check_sentences.py
# Read and display the cleaned sentences

with open('cleaned_sentences.txt', 'r', encoding='utf-8') as file:
    content = file.read()

print("CONTENT OF cleaned_sentences.txt:")
print("="*50)
print(content)
