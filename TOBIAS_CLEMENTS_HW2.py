class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def get_info(self):
        return f"Make: {self.make}, Model: {self.model}, Year: {self.year}"


class Car(Vehicle):
    def __init__(self, make, model, year, num_doors):
        super().__init__(make, model, year)
        self.num_doors = num_doors

    def honk(self):
        print("Honk! Honk! From Car")
    def get_info(self):
        return super().get_info() + f", Number of Doors: {self.num_doors}"


class Motorcycle(Vehicle):
    def __init__(self, make, model, year, type):
        super().__init__(make, model, year)
        self.type = type
    def honk(self):
        print("Honk! Honk! From Motorcycle")
    def get_info(self):
        return super().get_info() + f", Type: {self.type}"


class Truck(Vehicle):
    def __init__(self, make, model, year, capacity):
        super().__init__(make, model, year)
        self.capacity = capacity
    def honk(self):
        print("Honk! Honk! From Truck")
    def get_info(self):
        return super().get_info() + f", Capacity: {self.capacity}"


class PickupTruck(Car):
    def __init__(self, make, model, year, num_doors, capacity, has_cover):
        super().__init__(make, model, year, num_doors)
        self.capacity = capacity
        self.has_cover = has_cover

    def get_info(self):
        car_info = super().get_info()
        truck_info = f"Capacity: {self.capacity}, Has Cover: {self.has_cover}"
        return f"{car_info}, {truck_info}"


# This section of the code is used to define objects that will display the information covering each topic
if __name__ == "__main__":
    car = Car("Ford", "Mustang", 1964, 2)
    motorcycle = Motorcycle("Harley-Davidson", "Sportster", 2020, "1200")
    truck = Truck("Chevrolet", "Ford F-150", 2015, 25)
    pickup_truck = PickupTruck("Hyundai", "SUV", "2023", 4, 30, False)

    print("Car:")
    car.honk()
    print(car.get_info())

    print("\nMotorcycle:")
    motorcycle.honk()
    print(motorcycle.get_info())

    print("\nTruck:")
    truck.honk()
    print(truck.get_info())

    print("\nPickup Truck:")
    print(pickup_truck.get_info())



