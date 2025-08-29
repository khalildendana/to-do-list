tasks = []


def show_tasks():
    if not tasks:
        print("\nNo tasks in the list!\n")
    else:
        print("\nYour To-Do List:")
        for i, (task, done) in enumerate(tasks, start=1):
            status = "✅ Done" if done else "❌ Not done"
            print(f"{i}. {task} - {status}")
        print()


def add_task():
    task = input("Enter a new task: ")
    tasks.append([task, False])  # False = not done yet
    print("Task added!\n")


def delete_task():
    show_tasks()
    if tasks:
        try:
            task_num = int(input("Enter the number of the task to delete: "))
            if 1 <= task_num <= len(tasks):
                removed = tasks.pop(task_num - 1)
                print(f"Task '{removed[0]}' deleted!\n")
            else:
                print("Invalid task number!\n")
        except ValueError:
            print("Please enter a valid number!\n")


def mark_done():
    show_tasks()
    if tasks:
        try:
            task_num = int(input("Enter the number of the task to mark as done: "))
            if 1 <= task_num <= len(tasks):
                tasks[task_num - 1][1] = True
                print(f"Task '{tasks[task_num - 1][0]}' marked as done!\n")
            else:
                print("Invalid task number!\n")
        except ValueError:
            print("Please enter a valid number!\n")


def main():
    while True:
        print("===== TO-DO LIST MANAGER =====")
        print("1. Show tasks")
        print("2. Add task")
        print("3. Delete task")
        print("4. Mark task as done")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            mark_done()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please select 1-5.\n")


if __name__ == "__main__":
    main()