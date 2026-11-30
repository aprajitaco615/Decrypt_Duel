def get_rails(message):
    while True:
        try:
            rails =int(input('Enter number of rails'))   
            if rails <= 0 :       #only accepts positive values for rails
                raise ValueError
            if rails > len(message)//2: 
                raise ValueError 
            break 
        except ValueError:
            print('Please enter a valid numerical value less than half the length of message')

        return rails