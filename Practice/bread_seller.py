#Bread seller
#Ask for the price of one loaf, the number of loafs and the amount paid. 
#print he total and the change, both to 2 decimal places.

price_of_loaf = input('What is the price of one loaf?: ')
number_of_loaf = int(input('How many loafs of bread?: '))
amount_paid = float(input('How much was paid?: '))

print()

print(f'Price of one loaf: {price_of_loaf}')
print(f'Number of loaves: {number_of_loaf}')
print(f'Amount paid: {amount_paid}')

total = float(price_of_loaf) * number_of_loaf
print(f'Total: {total:.2f}')

change = amount_paid - total
print (f'Change: {change:.2f}')