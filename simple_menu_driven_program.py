# Create a menu that offers three options: “1. Say Hello”, “2. Calculate Square”, and “3. Exit”. The program should perform the action based on the number the user types.

def say_hello():
    print("Hello! Welcome to Python programming.")


def calculate_square():
    num = int(input("Enter a number: "))
    print("Square:", num ** 2)


def main():
    while True:
        print("\n===== MENU =====")
        print("1. Say Hello")
        print("2. Calculate Square")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            say_hello()
        elif choice == "2":
            calculate_square()
        elif choice == "3":
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
