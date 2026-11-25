class car:
    def __init__(self):
        self.brand="BMW"
        self.color="Black"
        self.price=9.80
    def start_engine(self):
        print(self.brand + " engine started")
    def start_gear(self):
        print(self.brand + " gear started")
    def accelerate(self):
        print(self.brand + " car is accelerating")
c1=car()
print(c1.brand)
print(c1.price)
print(c1.color)
c1.start_engine()
c1.start_gear()
c1.accelerate()