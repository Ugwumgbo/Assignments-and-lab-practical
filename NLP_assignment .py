import random


my_string = """Emeka is a student of Bangor University. He is studying Msc. Language Technology. Python is a programming language. NLP means Natural Language Processing. Text analysis is fun. 
Learning to code takes practice. Random words make interesting text. Files store data permanently. 
Computers process information quickly. Students learn new skills every day. Bangor is in Wales. 
The United Kingdom has many universities. Education opens many doors.""";
text = my_string.split(); 
# print(text)

random_char = ' '.join(random.choices(text, k=16000));#joining char
print(random_char)
len_char = len(random_char)
print(f"The length of the characters is {len_char}.");

with open('random_text01.txt', 'w') as outfile: # To create a file of the random character file in the same folder    
    print(random_char, file=outfile);