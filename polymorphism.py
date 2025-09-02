# Parent class
class Vehicle:
    def move(self):
        pass  

# Child class 1
class Car(Vehicle):
    def move(self):
        print("Driving ")

# Child class 2
class Plane(Vehicle):
    def move(self):
        print("Flying ")

# Child class 3
class Bicycle(Vehicle):
    def move(self):
        print("Cycling ")

#Testing Polymorphism
vehicles = [Car(), Plane(), Bicycle()]

for v in vehicles:
    v.move()  
