

def encrypt_text(fileName):
    with open(fileName, 'r') as inContent:
        with open('brown_encrypted.txt', 'w', encoding='utf-8') as outContent:
            encrypt_table = str.maketrans('athepasm','#78!$%@*');
            for line in inContent:
                encrypting = line.translate(encrypt_table);
                print(encrypting, file=outContent);
                # print('Encrypted successfully!')

encrypt_text('Brown.txt')               