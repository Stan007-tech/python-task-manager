import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.")
        return
    print("\n--- Your Tasks ---")
    for idx, task in enumerate(tasks, start=1):
        status = "✓" if task["done"] else " "
        print(f"{idx}. [{status}] {task['title']}")


def main():
    tasks = load_tasks()
    while True:
        print("\n1. View Tasks  2. Add Task  3. Complete Task  4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            title = input("Enter task description: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save_tasks(tasks)
                print("Task added!")
        elif choice == "3":
            show_tasks(tasks)
            num = input("Enter task number to mark complete: ").strip()
            if num.isdigit() and 1 <= int(num) <= len(tasks):
                tasks[int(num) - 1]["done"] = True
                save_tasks(tasks)
                print("Task marked as complete!")
            else:
                print("Invalid task number.")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
