class Phone:
    def __init__(self, brand, model, battery=100):
        self.brand = brand
        self.model = model
        self.battery = battery

    def charge(self, amount):
        if amount > 0:
            self.battery = min(100, self.battery + amount)
            print(f"Charged {self.model}. Battery: {self.battery}%")

    def use_app(self, app_name, drain):
        if drain <= self.battery:
            self.battery -= drain
            print(f"Used {app_name}. Battery: {self.battery}%")
        else:
            print(f"Not enough battery to run {app_name}.")

    def status(self):
        print(f"{self.brand} {self.model} | Battery: {self.battery}%")

phone = Phone("Samsung", "Galaxy S24", 50)
phone.use_app("YouTube", 20)
phone.charge(40)
phone.status()