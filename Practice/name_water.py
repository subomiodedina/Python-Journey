name = input('What is your name?: ').title()

cup_of_water = input(name + ', how many cups of water do you drink per day?: ')

water_per_week = int(cup_of_water) * 7
print (name + " drinks " + str(water_per_week) + " cup(s) of water every week")
