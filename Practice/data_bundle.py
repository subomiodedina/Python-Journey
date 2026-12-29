#Data bundle duration calculator

name = input ('What is your name? ').title().strip()
bundle_price = float(input (f'Hi {name}, what is the price of your data bundle? ').strip())
bundle_amount = int(input('How many bundles would you like to buy? ').strip())
bundle_total = bundle_price * bundle_amount

duration = int(input ('What is the total number of days they must last? ').strip())
convert_to_week = duration // 7
duration_days_rem = duration % 7

print (f'{name}, you will pay {bundle_total:.2f}.')
print (f'That covers {convert_to_week} weeks and {duration_days_rem} days.')