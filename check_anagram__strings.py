# Write a program to check if two strings are anagrams (formed by rearranging the letters of another, such as “listen” and “silent”).

def is_anagram(s1, s2):
    s1 = s1.lower().replace(" ", "")
    s2 = s2.lower().replace(" ", "")

    return sorted(s1) == sorted(s2)


if __name__ == "__main__":
    s1 = input("Enter the first string: ")
    s2 = input("Enter the second string: ")

    if is_anagram(s1, s2):
        print("The strings are anagrams.")
    else:
        print("The strings are not anagrams.")
