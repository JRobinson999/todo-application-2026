# To-Do List Application

tasks = []

def show_menu():
    print("\nWelcome to the To-Do List App!")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Delete a task")
    print("4. Quit")

def add_task():
    task = input("Enter a task: ").strip()

    if task == "":
        print("Task cannot be empty.")
    else:
        tasks.append(task)
        print("Task added successfully.")

def view_tasks():
    if len(tasks) == 0:
        print("There are no tasks to view.")
    else:
        print("\nYour Tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def delete_task():
    try:
        view_tasks()

        if len(tasks) == 0:
            return

        task_number = int(input("Enter the task number to delete: "))

        if task_number < 1 or task_number > len(tasks):
            print("That task does not exist.")
        else:
            removed_task = tasks.pop(task_number - 1)
            print(f"Deleted task: {removed_task}")

    except ValueError:
        print("Invalid input. Please enter a number.")
    else:
        print("Delete option finished.")
    finally:
        print("Returning to menu...")

def main():
    while True:
        show_menu()

        try:
            choice = input("Choose an option: ")

            if choice == "1":
                add_task()
            elif choice == "2":
                view_tasks()
            elif choice == "3":
                delete_task()
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please choose 1, 2, 3, or 4.")

        except Exception as error:
            print("Something went wrong:", error)
        finally:
            print("")

main()