#Film length
#Ask for a film length and show it as hours and minutes.

film_length = int(input('What is the film lenght in minutes: '))
length_in_hours = film_length // 60
minutes_rem = film_length % 60

print (f'Film length in minutes: {film_length}')
print (f'{length_in_hours} hours and {minutes_rem} minutes')