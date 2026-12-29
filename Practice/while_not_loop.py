name = ''
count = 0

while not name: 
    print ('What is your name? ') #Ask for the name until something is typed.
    name = input()
    count = count + 1 #count each time i ask for the name.

print (f'Hello {name} {count} times')    #print the name and the number of times i asked for it.