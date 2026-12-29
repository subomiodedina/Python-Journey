#Ask for a name and minutes of exercise per day. Calculate the total minutes of exercise per week and print it out.

name = input('What is your name? ').title()
minutes = input(f'How many minutes does {name} exercise per day? ')

hours_per_day = int(minutes) / 60
hours_per_week = hours_per_day * 7
print (f'{name} exercises {hours_per_week:.2f} hours per week.')
