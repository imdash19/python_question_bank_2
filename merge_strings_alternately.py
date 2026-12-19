# Given two strings, s1 and s2, create a third string made of the first char of s1, then the last char of s2, Next, the second char of s1 and the second-to-last char of s2, and so on. Any left-over chars go at the end of the result.

def merge_strings(s1, s2):
    result = ""

    for i in range(min(len(s1), len(s2))):
        result += s1[i] + s2[-(i + 1)]

    if len(s1) > len(s2):
        result += s1[len(s2):]
    elif len(s2) > len(s1):
        result += s2[:len(s2) - len(s1)][::-1]

    return result


if __name__ == "__main__":
    s1 = input("Enter the first string: ")
    s2 = input("Enter the second string: ")

    result = merge_strings(s1, s2)

    print("New String:", result)
