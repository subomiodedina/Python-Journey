# Ask for a city name until something gets typed.

city = ''
count = 0
while not city:
    print ('Please input a city.')
    city = input('City name: ').title().strip()
    
    count = count + 1
print (f'You live in {city}.')
print (f'I asked {count} times.')
