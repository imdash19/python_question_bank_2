# Create a system using a dictionary of dictionaries to manage student records. Implement functions to add_student, update_grade, and display_all. Each student should have a unique ID.

students = {}

def add_student(student_id, name, grade):
    if student_id in students:
        print("Student ID already exists.")
    else:
        students[student_id] = {
            "name": name,
            "grade": grade
        }
        print("Student added successfully.")

def update_grade(student_id, new_grade):
    if student_id in students:
        students[student_id]["grade"] = new_grade
        print("Grade updated successfully.")
    else:
        print("Student ID not found.")

def display_all():
    if not students:
        print("No student records found.")
    else:
        print("\nStudent Records:")
        for student_id, details in students.items():
            print("ID:", student_id)
            print("Name:", details["name"])
            print("Grade:", details["grade"])
            print("-------------------")


while True:
    print("\n1. Add Student")
    print("2. Update Grade")
    print("3. Display All")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_id = input("Enter student ID: ")
        name = input("Enter student name: ")
        grade = float(input("Enter student grade: "))
        add_student(student_id, name, grade)

    elif choice == "2":
        student_id = input("Enter student ID: ")
        new_grade = float(input("Enter new grade: "))
        update_grade(student_id, new_grade)

    elif choice == "3":
        display_all()

    elif choice == "4":
        print("Exiting student management system.")
        break

    else:
        print("Invalid choice.")
