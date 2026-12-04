# Implement a function that encrypts a message by shifting each letter by a fixed number of positions in the alphabet. It should handle uppercase, lowercase, and ignore non-alphabetic characters.

def encrypt_message(message, shift):
    encrypted_message = ""

    shift = shift % 26

    for char in message:
        if char.isupper():
            encrypted_message += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        elif char.islower():
            encrypted_message += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            encrypted_message += char

    return encrypted_message


message = input("Enter your message: ")
shift = int(input("Enter the shift value: "))

result = encrypt_message(message, shift)

print("Encrypted Message:", result)
