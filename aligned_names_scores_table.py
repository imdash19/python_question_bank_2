# You have two lists: names = ["Alice", "Bob", "Charlie"] and scores = [85, 92, 78]. Print these as a table with aligned columns.

names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]

print("{:<15} {:>10}".format("Name", "Score"))
print("-" * 26)

for name, score in zip(names, scores):
    print("{:<15} {:>10}".format(name, score))
