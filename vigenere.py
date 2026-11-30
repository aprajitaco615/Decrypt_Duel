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




    
