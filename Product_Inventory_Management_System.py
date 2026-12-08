'''Product Inventory Management System
Project – Version 1

Build a small inventory application using Python dictionaries and tuples.'''

products = {
    "Laptop": (55000, 5),
    "Mobile": (20000, 10),
    "Tablet": (30000, 3)
}

print("===== PRODUCT INVENTORY =====")

total_value = 0

for name, details in products.items():
    price, quantity = details

    print(
        name,
        "Price:", price,
        "Quantity:", quantity
    )

    total_value += price * quantity

print("Total Inventory Value:", total_value)

print("\nLow Stock Products:")

for name, details in products.items():
    price, quantity = details

    if quantity < 5:
        print(name)