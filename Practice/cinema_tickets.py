#Ask for the user's age and the day of the week, then calculate the ticket price based on the following rules:



age = int(input('Enter your age: ').strip())

day = input('Enter the day of the week: ').strip().title()
ticket_price = 2000

if age < 12:            #If the user is under 12 years old, the ticket price is half of the regular price of 2000.
    ticket_price = int(ticket_price / 2)
else:
    ticket_price = ticket_price

if day == 'Tuesday':            #If the day is Tuesday, the ticket price reduces by 500.
    ticket_price = int(ticket_price - 500)
else:
    ticket_price = ticket_price

print (f'Your ticket costs {ticket_price}.')

