name = input('What is your name? ').title()

eggs = input(f'How many eggs does {name} eat per day? ')
    
eggs_per_month = int(eggs) * 30
print (f'{name} eats {eggs_per_month} eggs per month.')