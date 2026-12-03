# Build a simple CLI app that allows users to add tasks to a text file, view the current list, and “clear” the list. The tasks should persist even after the program is closed.

def add_task():
    task = input("Enter a task: ")

    with open("tasks.txt", "a") as file:
        file.write(task + "\n")

    print("Task added successfully!")


def view_tasks():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

        if not tasks:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task.strip()}")

    except FileNotFoundError:
        print("No tasks available.")


def clear_tasks():
    with open("tasks.txt", "w") as file:
        pass

    print("All tasks cleared successfully!")


while True:
    print("\n===== TASK MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Clear Tasks")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        clear_tasks()
    elif choice == "4":
        print("Exiting Task Manager. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
