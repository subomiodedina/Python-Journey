#Ask for a name and how many characters it has.

name = input('What is your name: ').title().strip()
print(f'{name}, your name has {len(name)} characters.')