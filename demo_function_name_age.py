#  Write a function called demo() that accepts two parameters: a name and an age. The function should print these values directly to the console.

def demo(name, age):
    print("Name:", name)
    print("Age:", age)


if __name__ == "__main__":
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))

    demo(name, age)
