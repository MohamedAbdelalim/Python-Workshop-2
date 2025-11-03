class Vehicle:

    total_vehicles = 0

    def __init__(self, vehicle_id, brand, model, rental_price_per_day, is_rented=False):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.model = model
        self.rental_price_per_day = rental_price_per_day
        self.is_rented = is_rented

        Vehicle.total_vehicles +=1

    def rent(self):
        if self.is_rented:
            print("Vehicle is already rented")
            return
        self.is_rented = True


    def return_vehicle(self):
        if  self.is_rented:
            self.is_rented = False

    def calculate_rental_cost(self, days):
        return self.rental_price_per_day * days

    def get_details(self):
        if self.is_rented:
            return f'{__class__.__name__} - {self.brand} {self.model} ID: {self.vehicle_id} - ${self.rental_price_per_day}/day Unavailable'
        else:
            return f'{__class__.__name__} - {self.brand} {self.model} ID: {self.vehicle_id} - ${self.rental_price_per_day}/day Available'


class Car(Vehicle):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day, num_doors):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.num_doors = num_doors


class Motorcycle(Vehicle):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day, engine_cc):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.engine_cc = engine_cc

    def get_details(self):
        if self.is_rented:
            return f'{__class__.__name__} - {self.brand} {self.model} ({self.engine_cc}cc) ID: {self.vehicle_id} - ${self.rental_price_per_day}/day Unavailable'
        else:
            return f'{__class__.__name__} - {self.brand} {self.model} ({self.engine_cc}cc) ID: {self.vehicle_id} - ${self.rental_price_per_day}/day Available'

    def calculate_rental_cost(self, days):
        return self.rental_price_per_day * days * 0.7


class Truck(Vehicle):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day, cargo_capacity_tons):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.cargo_capacity_tons = cargo_capacity_tons

    def get_details(self):
        if self.is_rented:
            return f'{__class__.__name__} - {self.brand} {self.model} ({self.cargo_capacity_tons} capacity per tons) ID: {self.vehicle_id} - ${self.rental_price_per_day}/day Unavailable'
        else:
            return f'{__class__.__name__} - {self.brand} {self.model} ({self.cargo_capacity_tons} capacity per tons) ID: {self.vehicle_id} - ${self.rental_price_per_day}/day Available'

    def calculate_rental_cost(self, days):
        return self.rental_price_per_day * days * 1.5


car = Car("V001", "Toyota", "Camry", 50, 4)
motorcycle = Motorcycle("V002", "Harley", "Street 750", 40, 750)
truck = Truck("V003", "Ford", "F-150", 80, 2.5)
car.rent()
print(car.is_rented)

cost = car.calculate_rental_cost(5)
print(f"Rental cost for 5 days: ${cost}")
print(motorcycle.get_details())
car.rent()
car.return_vehicle()
print(car.is_rented)
print(f"Total vehicles: {Vehicle.total_vehicles}")