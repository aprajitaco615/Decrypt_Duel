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


    
