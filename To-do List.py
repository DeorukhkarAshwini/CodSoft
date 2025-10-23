tasks = []

def show_menu():
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Mark Task as Completed")
    print("5. Delete Task")
    print("6. Exit")

def add_task():
    task = input("Enter new task: ")
    tasks.append({"task": task, "status": "Pending"})
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks found.")
    else:
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t['task']} [{t['status']}]")

def update_task():
    view_tasks()
    try:
        task_no = int(input("Enter task number to update: "))
        new_task = input("Enter new task description: ")
        tasks[task_no - 1]["task"] = new_task
        print("Task updated successfully!")
    except (IndexError, ValueError):
        print("Invalid task number.")

def mark_completed():
    view_tasks()
    try:
        task_no = int(input("Enter task number to mark completed: "))
        tasks[task_no - 1]["status"] = "Completed"
        print("Task marked as completed!")
    except (IndexError, ValueError):
        print("Invalid task number.")

def delete_task():
    view_tasks()
    try:
        task_no = int(input("Enter task number to delete: "))
        tasks.pop(task_no - 1)
        print("Task deleted successfully!")
    except (IndexError, ValueError):
        print("Invalid task number.")

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        mark_completed()
    elif choice == "5":
        delete_task()
    elif choice == "6":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")