# Write a script that takes a long block of messy text and extracts all valid email addresses using the re module.

import re

text = input("Enter your text: ")

pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'

emails = re.findall(pattern, text)

if emails:
    print("Extracted Email Addresses:")
    for email in emails:
        print(email)
else:
    print("No valid email addresses found.")
