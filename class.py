# Parent class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery   # percentage

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"Battery charged. Current level: {self.battery}%")

    def check_status(self):
        print(f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.battery}%")

# Child class (Inheritance + Polymorphism)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, gpu_power):
        super().__init__(brand, model, storage, battery)  
        self.gpu_power = gpu_power 

    # Overriding method (Polymorphism)
    def check_status(self):
        print(f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.battery}% | GPU: {self.gpu_power}")

    def play_game(self, game_name):
        if self.battery > 20:
            print(f"Playing {game_name} on {self.brand} {self.model} 🎮")
            self.battery -= 20
        else:
            print("Battery too low! Please charge your phone.")

# Creating normal smartphone
phone1 = Smartphone("Samsung", "Galaxy S21", 128, 50)
phone1.check_status()
phone1.make_call("0722000000")
phone1.charge(30)
phone1.check_status()

print("\n")

# Creating a gaming smartphone
gaming_phone = GamingPhone("Asus", "ROG Phone 6", 256, 70, "High Performance GPU")
gaming_phone.check_status()
gaming_phone.play_game("Call of Duty Mobile")
gaming_phone.check_status()
