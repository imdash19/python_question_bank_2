# Create two classes, Flyer (with a fly() method) and Swimmer (with a swim() method). Create a Duck class that inherits from both. Use the __mro__ attribute to inspect the search order.

class Flyer:
    def fly(self):
        print("Duck is flying.")

class Swimmer:
    def swim(self):
        print("Duck is swimming.")

class Duck(Flyer, Swimmer):
    def quack(self):
        print("Duck is quacking.")

duck = Duck()

duck.fly()
duck.swim()
duck.quack()

print("\nMethod Resolution Order:")
for cls in Duck.__mro__:
    print(cls.__name__)
