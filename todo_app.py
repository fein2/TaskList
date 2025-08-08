def load_tasks():
    """Loads tasks from a text file."""
    try:
        with open("tasks.txt", "r") as file:
            return [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    """Saves tasks to a text file."""
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

def view_tasks(tasks):
    """Displays all tasks."""
    if not tasks:
        print("Your to-do list is empty.")
    else:
        print("Your To-Do List:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def add_task(tasks, new_task):
    """Adds a new task to the list."""
    tasks.append(new_task)
    print(f"Task '{new_task}' added.")

def delete_task(tasks, task_number):
    """Deletes a task by its number."""
    try:
        task_to_delete = tasks.pop(task_number - 1)
        print(f"Task '{task_to_delete}' deleted.")
    except IndexError:
        print("Invalid task number.")

def main():
    """Main function to run the application."""
    tasks = load_tasks()
    while True:
        print("\nOptions:")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Delete a task")
        print("4. Save and exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            new_task = input("Enter the new task: ")
            add_task(tasks, new_task)
        elif choice == '3':
            view_tasks(tasks)
            task_number = int(input("Enter the task number to delete: "))
            delete_task(tasks, task_number)
        elif choice == '4':
            save_tasks(tasks)
            print("Tasks saved. Exiting.")
            break
        else:
            print("Invalid choice. Please enter a number from 1-4.")

if __name__ == "__main__":
    main()