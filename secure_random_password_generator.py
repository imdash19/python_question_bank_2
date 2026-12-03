# Write a script that generates a random, secure password. The user should be able to specify the desired length, and the password must include a mix of uppercase letters, lowercase letters, numbers, and symbols.

import secrets
import string

def generate_password(length):
    if length < 4:
        return "Password length must be at least 4."

    uppercase = secrets.choice(string.ascii_uppercase)
    lowercase = secrets.choice(string.ascii_lowercase)
    number = secrets.choice(string.digits)
    symbol = secrets.choice(string.punctuation)

    all_characters = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits +
        string.punctuation
    )

    password = [uppercase, lowercase, number, symbol]

    for _ in range(length - 4):
        password.append(secrets.choice(all_characters))

    secrets.SystemRandom().shuffle(password)

    return ''.join(password)


length = int(input("Enter the desired password length: "))

password = generate_password(length)

print("Generated Password:", password)
