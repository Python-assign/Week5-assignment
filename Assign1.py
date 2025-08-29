"""Assignment 1.

# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in %
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")
    
    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"{self.brand} {self.model} charged to {self.battery}%")
    
    def __str__(self):
        return f"{self.brand} {self.model} ({self.storage}GB, Battery: {self.battery}%)"


# Derived class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        # Call parent constructor
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system
    
    def play_game(self, game_name, battery_usage):
        if self.battery > battery_usage:
            self.battery -= battery_usage
            print(f"Playing {game_name} on {self.brand} {self.model} with {self.cooling_system} cooling...")
        else:
            print(f"Not enough battery to play {game_name}. Please charge your phone!")

    # Polymorphism: Overriding the __str__ method
    def __str__(self):
        return f"{self.brand} {self.model} ({self.storage}GB, Battery: {self.battery}%, Cooling: {self.cooling_system})"


# Example usage
phone1 = Smartphone("Samsung", "Galaxy S22", 128, 75)
gaming_phone = GamingPhone("Asus", "ROG 5", 256, 90, "Liquid Cooling")

print(phone1)
phone1.call("+254712345678")
phone1.charge(20)

print("\n" + str(gaming_phone))
gaming_phone.play_game("PUBG", 30)
gaming_phone.charge(15)

"""""

"""Assignment 2
# Base class
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method!")


# Subclasses with their own move() behavior
class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road...")


class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky...")


class Boat(Vehicle):
    def move(self):
        print("🚤 Sailing on the water...")


class Bicycle(Vehicle):
    def move(self):
        print("🚴 Pedaling on the path...")


# Example usage
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for v in vehicles:
    v.move()   # Same method call, different behaviors

    """