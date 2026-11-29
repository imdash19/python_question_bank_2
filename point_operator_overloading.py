# Create a Point class that represents (x, y) coordinates. Implement __str__ so that printing the object looks like (x, y) and implement __add__ so that p1 + p2 adds the coordinates together.

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)


x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))

x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

p1 = Point(x1, y1)
p2 = Point(x2, y2)

result = p1 + p2

print("Point 1:", p1)
print("Point 2:", p2)
print("Sum:", result)
