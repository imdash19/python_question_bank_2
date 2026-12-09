# Take a list of favorite fruits and save each fruit onto a new line in a file named fruits.txt.

def save_fruits():
    fruits = input("Enter your favorite fruits separated by spaces: ").split()

    with open("fruits.txt", "w") as file:
        for fruit in fruits:
            file.write(fruit + "\n")

    print("Fruits saved successfully!")


if __name__ == "__main__":
    save_fruits()
