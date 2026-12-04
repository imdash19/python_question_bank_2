# Create a Circle class with a radius attribute. Implement area as a property. If the user changes the radius, the area should reflect the change automatically without needing a manual function call.

import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):
        return math.pi * self.radius ** 2


radius = float(input("Enter the circle radius: "))

circle = Circle(radius)

print("Area:", round(circle.area, 2))

new_radius = float(input("Enter the new radius: "))
circle.radius = new_radius

print("Updated Area:", round(circle.area, 2))
