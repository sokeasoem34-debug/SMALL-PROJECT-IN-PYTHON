import csv
from product import Product
from inventory import products

def save_to_csv(filename="shop_data.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        for p in products:
            writer.writerow([p.name, p.price, p.qty])

def load_from_csv(filename="shop_data.csv"):
    with open(filename, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            name, price, qty = row
            products.append(Product(name, price, qty))
