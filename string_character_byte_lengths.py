# For each string in a list, print its length in characters, its length in bytes when encoded as UTF-8, and the characters that need more than one byte.

def analyze_strings(strings):
    for string in strings:
        char_length = len(string)
        byte_length = len(string.encode("utf-8"))
        multibyte_chars = [char for char in string if len(char.encode("utf-8")) > 1]

        print("\nString:", string)
        print("Character length:", char_length)
        print("UTF-8 byte length:", byte_length)
        print("Multibyte characters:", multibyte_chars)


if __name__ == "__main__":
    strings = input("Enter strings separated by commas: ").split(",")
    analyze_strings(strings)
