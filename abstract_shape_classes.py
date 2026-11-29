# Create an abstract base class Shape with an abstract method area(). Then, implement two subclasses, Circle and Square, that provide the actual logic for calculating their respective areas.

from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


radius = float(input("Enter circle radius: "))
side = float(input("Enter square side: "))

circle = Circle(radius)
square = Square(side)

print(f"Circle Area: {circle.area():.2f}")
print(f"Square Area: {square.area():.2f}")
