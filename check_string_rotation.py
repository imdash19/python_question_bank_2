# Write a program to check if one string is a rotation of another (e.g., “waterbottle” is a rotation of “erbottlewat”).

def is_rotation(s1, s2):
    if len(s1) != len(s2):
        return False

    return s2 in (s1 + s1)


if __name__ == "__main__":
    s1 = input("Enter the first string: ")
    s2 = input("Enter the second string: ")

    if is_rotation(s1, s2):
        print("The strings are rotations of each other.")
    else:
        print("The strings are not rotations of each other.")
