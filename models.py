# models.py

class Passenger:
    def __init__(self, name, age, baggage):
        self.name = name
        self.age = age
        self.baggage = baggage
        self.fare = 0.0
