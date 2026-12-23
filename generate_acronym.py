# Write a program to generate an acronym from a given phrase (e.g., “Random Access Memory” becomes “RAM”).

def generate_acronym(phrase):
    words = phrase.split()
    acronym = ""

    for word in words:
        acronym += word[0].upper()

    return acronym


if __name__ == "__main__":
    phrase = input("Enter a phrase: ")
    print("Acronym:", generate_acronym(phrase))
