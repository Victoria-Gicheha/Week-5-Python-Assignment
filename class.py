# Assignment 1: Design Your Own Class

class Smartphone:
    def __init__(self, brand, model, battery=100):
        self.brand = brand
        self.model = model
        self._battery = battery   # protected attribute (encapsulation)

    def use(self, amount):
        """Simulate using the phone (reduce battery)."""
        if self._battery - amount >= 0:
            self._battery -= amount
            print(f"{self.model} used for {amount}%. Battery left: {self._battery}%.")
        else:
            print("Battery too low!")

    def charge(self):
        """Recharge the phone."""
        self._battery = 100
        print(f"{self.model} is now fully charged.")

    def get_battery(self):
        """Encapsulation: getter for battery."""
        return self._battery


# Inheritance Example
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery=100, gpu="Adreno"):
        super().__init__(brand, model, battery)
        self.gpu = gpu

    # Polymorphism: override use()
    def use(self, amount):
        """Gaming uses more battery than normal use."""
        drain = amount * 1.5  # gaming consumes 1.5x battery
        if self._battery - drain >= 0:
            self._battery -= drain
            print(f"{self.model} (Gaming) played for {amount}%. Battery left: {self._battery:.0f}%.")
        else:
            print("Battery drained while gaming!")


# Demo
if __name__ == "__main__":
    phone1 = Smartphone("Samsung", "Galaxy S25")
    phone1.use(20)
    print("Battery level:", phone1.get_battery())
    phone1.charge()

    gamer = GamingPhone("Asus", "ROG Phone 8")
    gamer.use(20)  # overridden method
