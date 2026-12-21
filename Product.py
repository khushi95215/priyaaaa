class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def add_stock(self, qty):
        if qty > 0:
            self.stock += qty
            print(f"Added {qty} to {self.name}. Stock: {self.stock}")

    def buy(self, qty):
        if 0 < qty <= self.stock:
            self.stock -= qty
            total = qty * self.price
            print(f"Bought {qty} x {self.name} for {total}. Left: {self.stock}")
            return total
        print(f"Not enough stock for {self.name}.")
        return 0

p1 = Product("Notebook", 120, 10)
p1.buy(3)
p1.add_stock(5)