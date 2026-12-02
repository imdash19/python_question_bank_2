# Write a function that takes a string and returns a “Strength Score” (0–5). The password gets 1 point for meeting each criteria: 8+ characters, has uppercase, has lowercase, has a digit, and has a special character (e.g., !, @, #).

def password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(not char.isalnum() for char in password):
        score += 1

    return score


password = input("Enter your password: ")

score = password_strength(password)

print("Password Strength Score:", score, "/ 5")
