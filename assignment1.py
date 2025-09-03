# Smartphone Class Assignment

# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def make_call(self, number):
        return f"{self.brand} {self.model} is calling {number} 📞"
    
    def install_app(self, app_name):
        return f"{app_name} has been installed on {self.model} ✅"
    
    def __str__(self):
        return f"Smartphone({self.brand}, {self.model}, {self.storage}GB)"


# Subclass (Inheritance Example)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, cooling_system):
        # Call the parent constructor
        super().__init__(brand, model, storage)
        self.cooling_system = cooling_system
    
    def play_game(self, game_name):
        return f"Playing {game_name} smoothly on {self.model} with {self.cooling_system} cooling 🎮"

    # Polymorphism / Method overriding
    def install_app(self, app_name):
        return f"{app_name} optimized for gaming is installed on {self.model} ⚡"


# Encapsulation Example
class Battery:
    def __init__(self, capacity):
        self.__capacity = capacity   # Private attribute

    def get_capacity(self):
        return f"Battery capacity is {self.__capacity}mAh 🔋"
