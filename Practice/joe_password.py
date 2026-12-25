while True:
    print ('Who are you? ')
    name = input()
    if name == 'Joe':
        print ('Hello, Joe. What is the password? (It is a fish.) ')
    else:
            print ('Access denied!. WTFFF?')
    password = input()
    if password == 'swordfish':
        break
    else:
        print ('Access denied!. WTFFF?')
print ('Access Granted!')