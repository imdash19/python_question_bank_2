# Write a program to check if two strings are balanced. For example, strings s1 and s2 are balanced if all the characters in s1 are present in s2. The character’s position doesn’t matter.

def is_balanced(s1, s2):
    for char in s1:
        if char not in s2:
            return False

    return True


if __name__ == "__main__":
    s1 = input("Enter the first string: ")
    s2 = input("Enter the second string: ")

    if is_balanced(s1, s2):
        print("The strings are balanced.")
    else:
        print("The strings are not balanced.")
