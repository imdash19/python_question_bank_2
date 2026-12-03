# Create a script that asks for an email address and validates it against a comprehensive Regular Expression. It should check for a username, the @ symbol, a domain name, and a valid top-level domain (like .com or .org).

import re

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.fullmatch(pattern, email) is not None


email = input("Enter your email address: ")

if validate_email(email):
    print("Valid email address.")
else:
    print("Invalid email address.")
