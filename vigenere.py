def main(): 
    key = get_keyword
    key = prepare_key("Hello", key)

def get_keyword(): 
    while True: 
        try: 
            key = input("Enter keyword : ")

            if not key.isalpha(): 
                raise ValueError
            return key
        except ValueError: 
            print("Please enter a valid alphabet-only key")


def prepare_key(message, key):
    m_len = len(message) 
    k_len = len(key) 

    if k_len<m_len: 
        multiple = m_len/k_len + 1
        key = ( key*multiple )[:m_len]
    else: 
        key = key[:m_len]

    return key 


def encryption_vigenere(message, key): 
    enc_mes = ""

    for index in range(len(message)):
        char = message[index]
        
        if char.isalpha():
            shift = ord(key[index].upper()) - 65 #decides the shift value by the letter in the keyword 
            
            if char.isupper():
                new_char = (ord(char) - 65 + shift) % 26 + 65 
            else:
                new_char = (ord(char) - 97 + shift) % 26 + 97 
                
            enc_mes += chr(new_char)
        else:
            enc_mes += char

    return enc_mes



            

    
