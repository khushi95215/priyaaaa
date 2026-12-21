class Car:
    def __init__(self, model):
        self.model = model
        self._clutch_engaged = False
        self._fuel_ready = False
        self.is_running = False

    def _engage_clutch(self):
        self._clutch_engaged = True

    def _check_fuel_system(self):
        self._fuel_ready = True

    def start(self):
        self._engage_clutch()
        self._check_fuel_system()
        self.is_running = True
        print(f"{self.model} started smoothly.")

    def stop(self):
        self._clutch_engaged = False
        self.is_running = False
        print(f"{self.model} stopped.")

car = Car("Nexon")
car.start()
car.stop()