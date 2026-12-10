# Create a function func1() such that it can accept a variable number of arguments and print all of them. Whether you pass two numbers or five, the function should handle them all without error.

def func1(*args):
    for value in args:
        print(value)


if __name__ == "__main__":
    func1(10, 20)
    func1(10, 20, 30, 40, 50)
