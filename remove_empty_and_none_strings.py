# Given a list of strings, remove any empty strings or None values from it.

def remove_empty_values(strings):
    return [string for string in strings if string is not None and string != ""]


if __name__ == "__main__":
    strings = ["Python", "", "Java", None, "Django", "", "C++", None]

    result = remove_empty_values(strings)

    print("Updated List:", result)
