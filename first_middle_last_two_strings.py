# Given two strings, s1 and s2, create a new string from the first, middle, and last characters of each input string.

def create_new_string(s1, s2):
    result = s1[0] + s2[0]

    result += s1[len(s1) // 2] + s2[len(s2) // 2]

    result += s1[-1] + s2[-1]

    return result


if __name__ == "__main__":
    s1 = input("Enter the first string: ")
    s2 = input("Enter the second string: ")

    if s1 and s2:
        print("New String:", create_new_string(s1, s2))
    else:
        print("Please enter two non-empty strings.")
      
