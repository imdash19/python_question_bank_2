# Ask the user for a word and a number. Print the word right-aligned in a total field width of 20 characters, followed by the number.

word = input("Enter a word: ")
number = int(input("Enter a number: "))

print("{:>20} {}".format(word, number))
