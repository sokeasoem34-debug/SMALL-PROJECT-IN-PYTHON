
class Product:
    def __init__(self, name, price, qty):
        self.name = name
        self.price = float(price)
        self.qty = int(qty)

    def __str__(self):
        return f"{self.name} - ${self.price:.2f} x {self.qty}"
