def get_rails(message):
    while True:
        try:
            rails =int(input('Enter number of rails'))   
            if rails <= 0 :       #only accepts positive values for rails
                raise ValueError
            if rails > len(message)//2: 
                raise ValueError 
            return rails
            
        except ValueError:
            print('Please enter a valid numerical value less than half the length of message')

        

def encrypt_rail(message): 
    nRail = get_rails(message)
    rails = {}

    for i in range(nRail): #creating dict with n number of lists
        rails[i] = [] 

    counter = 0 
    
    for i in range(len(message)): 
        if counter>nRail-1: 
            counter = 0 
        rails[counter].append(message[i])
        counter += 1 

    enc_mes = []
    for i in range(nRail): 
        enc_mes.append(''.join(rails[i]))

    return ''.join(enc_mes)

    
