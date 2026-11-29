# Create a class Pizza that has a price attribute. Implement a @classmethod called margherita() that returns a pre-configured Pizza object and a @staticmethod called validate_topping() that checks if a topping is “healthy.”

class Pizza:
    def __init__(self, price):
        self.price = price

    @classmethod
    def margherita(cls):
        return cls(250)

    @staticmethod
    def validate_topping(topping):
        healthy_toppings = ["tomato", "onion", "capsicum", "spinach", "mushroom", "olive"]
        return topping.lower() in healthy_toppings


pizza = Pizza.margherita()

print("Margherita Pizza Price:", pizza.price)

topping = input("Enter a topping: ")

if Pizza.validate_topping(topping):
    print(topping, "is a healthy topping.")
else:
    print(topping, "is not a healthy topping.")
