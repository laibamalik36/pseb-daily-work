class Vehicle:
    
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand

    def action(self):
        print("Drive")


class bike(Vehicle):
    def __str__(self):
            return "Bike object is created."
    def __init__(self, color, brand):
        super().__init__(color, brand)
    def action(self):
        print("Ride")

class car(Vehicle):
    def __str__(self):
            return "Car object is created."
    def __init__(self, color, brand):
        super().__init__(color, brand) 


car1 = car("Red", "Honda")
car1.action()

print(car1.color)
print(car1.brand)

bike1 = bike("Blue", "Yamaha")
bike1.action()

print(bike1.color)
print(bike1.brand)
