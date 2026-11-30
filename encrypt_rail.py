def get_rails(message):
    while True:
        try:
            rails =int(input('Enter number of rails'))   
            if rails <= 0 :       #only accepts positive values for rails
                raise ValueError
            if rails > len(message)//2: 
                raise ValueError 
            if rails == 1:
                raise ValueError
            return rails
            
        except ValueError:
            print('Please enter a valid numerical value less than half the length of message but greater than 1!')

        

def encrypt_rail(message): 
    nRail = get_rails(message)
    rails = {}

    for i in range(nRail): #creating dict with n number of lists
        rails[i] = [] 

    counter = 0 
    direction = 1 
    
    for i in range(len(message)): 
        rails[counter].append(message[i])
        if (counter== nRail-1 and direction == 1) or (counter == 0 and direction == -1): 
            direction *= -1 
        
        counter += direction

    enc_mes = []
    for i in range(nRail): 
        enc_mes.append(''.join(rails[i]))

    return ''.join(enc_mes)

    
