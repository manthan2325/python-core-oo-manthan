products = [
    {'name': 'Laptop', 'stock': 5},
    {'name': 'Mouse', 'stock': 12},
    {'name': 'Webcam', 'stock': 0}
]

result = [product['name'].upper() for product in products if product['stock'] > 0]

print(result)