# You have a list of tuples representing students and their grades: [("Alice", 88), ("Bob", 75), ("Charlie", 92)]. Use the sorted() function and a lambda to sort this list based on the grades (the second element) in ascending order.

def main():
    students = [("Alice", 88), ("Bob", 75), ("Charlie", 92)]

    sorted_students = sorted(students, key=lambda student: student[1])

    print("Students sorted by grades:", sorted_students)


if __name__ == "__main__":
    main()
