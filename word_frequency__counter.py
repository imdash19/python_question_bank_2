# Write a function that takes a paragraph of text and returns a dictionary where the keys are unique words and the values are the number of times those words appear. Ensure the counter is case-insensitive and ignores punctuation.

import re

def count_words(paragraph):
    words = re.findall(r'\b\w+\b', paragraph.lower())

    word_count = {}

    for word in words:
        word_count[word] = word_count.get(word, 0) + 1

    return word_count


paragraph = input("Enter a paragraph: ")

result = count_words(paragraph)

print("Word Frequency:")
print(result)
