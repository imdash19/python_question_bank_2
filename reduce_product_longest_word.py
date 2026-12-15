# Use functools.reduce() to calculate the product of all numbers in a list, and then to find the longest word in a list of words (keep the first one if two words have the same length).

from functools import reduce


if __name__ == "__main__":
    numbers = [2, 3, 4, 5]
    words = ["Python", "Java", "JavaScript", "Programming", "Django"]

    product = reduce(lambda x, y: x * y, numbers)

    longest_word = reduce(
        lambda x, y: x if len(x) >= len(y) else y,
        words
    )

    print("Product of numbers:", product)
    print("Longest word:", longest_word)
