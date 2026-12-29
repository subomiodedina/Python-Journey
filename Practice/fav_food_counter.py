# ask for favourite food until something is typed
# count each time I ask
# print a sentence with the food
# print the count

food = ''
count = 0

while not food:
    print ('What is your favourite food? ')
    food = input()
    count = count + 1

print (f'You like {food}.')
print (f'I asked you {count} times.')