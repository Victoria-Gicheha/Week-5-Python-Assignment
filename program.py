# Activity 2: Polymorphism Challenge (Vehicles Example)

class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement move()")


class Car(Vehicle):
    def move(self):
        print("Driving 🚗")


class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")


class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")


# Demo
if __name__ == "__main__":
    # Polymorphism in action: same method, different outputs
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        v.move()
