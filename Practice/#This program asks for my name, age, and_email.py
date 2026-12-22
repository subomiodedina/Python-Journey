#This program asks for my name, age, and email address. It then prints out the information in a formatted way.

print('Hello ThereOla!')
print('What is your name?')
name = input('> ').strip().title()
print (f'Welcome: {name}')
print ('How  old are you?')
while True:
    try:
        age = int(input('> '))
        break
    except ValueError:
        print("Please enter a valid whole number for age.")
print ('What is your email address?')
while True:
    email = input('> ').strip()
    if '@' in email and '.' in email:
        break
    else:
        print("Please enter a valid email address containing '@' and '.'")
print()
print ('Here is what you entered:')
print (f'Name: {name}')
print (f'Age: {age}')
print (f'Email: {email}')
print ('Thank you for providing your information.')