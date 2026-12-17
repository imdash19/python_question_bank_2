# Write a program to find the total count of the substring “USA” in a given string, ignoring the case (i.e., both “usa” and “USA” should be counted).

def count_usa(string):
    return string.lower().count("usa")


if __name__ == "__main__":
    string = input("Enter a string: ")

    count = count_usa(string)

    print("Total count of USA:", count)
