class Car:
    def info(self):
        print(f"{self.brand},{self.model},{self.year},{self.color}, speed:{self.speed}km/hr")
    def __init__(self,brand,model,year,color):
        self.brand=brand
        self.model=model
        self.year=year
        self.color=color
        self.speed=5
    def acc(self):
        self.speed+=20
        print(f"{self.brand},{self.model} speed:{self.speed}km/hr")
    def dec(self):
        self.speed-=10
        if self.speed < 0:
            self.speed=0
        print(f"{self.brand},{self.model} speed:{self.speed}km/hr")
    def left(self):
        print("scrreech...turned left")
    def right(self):
        print("scrreeech...turned right")
    def park(self):
        print("screech.....parking.....parked")
        self.speed=0



