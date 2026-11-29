def encrypt_ceaser(message): 
    while True:
        try:
            jump=int(input('Enter value to jump'))
            break
        except ValueError:
            print('Please enter a valid numerical value')
        

    
    
    jump=jump%26
    
    
