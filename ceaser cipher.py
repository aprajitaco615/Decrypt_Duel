

def encrypt_ceaser(message): 
    jump = input_jump()
    
    enc_mes = ''

    for i in message:
        if i.isalpha(): #only jumps if it is an alphabet 
            new_char = ord(i) + jump 

            if i.isupper(): 
                if new_char>90: #wraps around if new value exceeds Z
                    z=new_char-90
                    new_char=65+z
        
            if i.islower():
                if new_char>122: #wraps around if new value exceeds z
                    z=new_char-122
                    new_char=97+z
        
            enc_mes += str((chr(new_char)))
        
        else:
            enc_mes += (i)
    
    return enc_mes   


def input_jump():
    while True:
        try:
            jump=int(input('Enter value to jump')) #only accepts positive values for jump 
            if jump <= 0 : 
                raise ValueError
            break 
        except ValueError:
            print('Please enter a valid numerical value')

        return jump%26