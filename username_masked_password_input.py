# Write a script that asks a user for their username using standard input and their password using masked input (where the characters don’t appear on the screen).

import getpass

def get_user_credentials():
    username = input("Enter your username: ")
    password = getpass.getpass("Enter your password: ")

    print("Username:", username)
    print("Password entered successfully.")


if __name__ == "__main__":
    get_user_credentials()
