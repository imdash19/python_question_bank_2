# Use the lambda keyword to create a small, anonymous function that takes one number and returns its square.

def main():
    square = lambda num: num ** 2

    num = int(input("Enter a number: "))

    print("Square:", square(num))


if __name__ == "__main__":
    main()
