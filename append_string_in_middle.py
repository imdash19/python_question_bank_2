# Given two strings, s1 and s2, create a new string by appending s2 in the middle of s1.

def append_middle(s1, s2):
    middle = len(s1) // 2
    return s1[:middle] + s2 + s1[middle:]


if __name__ == "__main__":
    s1 = input("Enter the first string: ")
    s2 = input("Enter the second string: ")

    result = append_middle(s1, s2)

    print("New String:", result)
