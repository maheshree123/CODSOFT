import json
import os

TASKS = 'tasks.json'

        
def load_tasks():
        if os.path.exists(TASKS):
            with open(TASKS,'r') as f:
                return json.load(f)
        return[]
   
def save_tasks(tasks):
    with open(TASKS, "w") as file:
        json.dump(tasks, file, indent=4)

def show_tasks(tasks):
    if not tasks:
        print("\n No tasks available.\n")
        return
    print("\n Your To-Do List:")
    for i, task in enumerate(tasks, 1):
        status = " Done" 
        if task["completed"]:
            status = "Done"
        else:
           status = "Pending"
        print(f"{i}. {task['title']} - {status}")
    print()

def add_task(tasks):
    title = input("Enter task title: ")
    tasks.append({"title": title, "completed": False})
    save_tasks(tasks)
    print(" Task added successfully!\n")

def complete_task(tasks):
    show_tasks(tasks)
    try:
        task_num = int(input("Enter task number to mark as complete: ")) - 1
        if 0 <= task_num < len(tasks):
            tasks[task_num]["completed"] = True
            save_tasks(tasks)
            print(" Task marked as completed!\n")
        else:
            print(" Invalid task number.\n")
    except ValueError:
        print(" Please enter a valid number.\n")

def delete_task(tasks):
    show_tasks(tasks)
    try:
        task_num = int(input("Enter task number to delete: ")) - 1
        if 0 <= task_num < len(tasks):
            removed = tasks.pop(task_num)
            save_tasks(tasks)
            print(f" Task '{removed['title']}' deleted.\n")
        else:
            print(" Invalid task number.\n")
    except ValueError:
        print(" Please enter a valid number.\n")

def main():
    tasks = load_tasks()
    while True:
        print("=== TO-DO LIST MENU ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print(" Exiting To-Do List. Have a productive day!")
            break
        else:
            print(" Invalid choice. Try again.\n")
main()
