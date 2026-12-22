products = {
    'Laptop': 990,
    'Smartphone': 600,
    'Tablet': 250,
    'Headphones': 70,
}
for index, product in enumerate(products), 1:
    print(index, product)

for index, product in enumerate(products.items(), 1):
    print(index, product)
