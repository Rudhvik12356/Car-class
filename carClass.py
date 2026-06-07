class Car:
    def __init__(self, brand, color, model):
        self.brand = brand
        self.color = color
        self.model = model

    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")
        
    def displayInformation(self):
        print(f"My car is a {self.brand} and it is the color {self.color}. The model is {self.model}")

myCar = Car("Honda", "Red", "Camry")
print("Color:", myCar.color)
myCar.start()
myCar.stop()
myCar.displayInformation()