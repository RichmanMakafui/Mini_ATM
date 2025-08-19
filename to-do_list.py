def main():
    tasks = []  # Each task will be a dictionary: {"desc": str, "priority": str}

    while True:
        choice = input(
            "\n=== To-Do List ===\n"
            "1. Add Task\n"
            "2. View Tasks\n"
            "3. Remove Task\n"
            "4. Exit\n"
            "Select an option: "
        ).strip()

        match choice:
            case "1":
                tasks = add_task(tasks)
            case "2":
                view_tasks(tasks)
            case "3":
                tasks = remove_task(tasks)
            case "4":
                if confirm_exit():
                    print("Goodbye!")
                    break
            case _:
                print("Invalid option. Please choose 1-4.")

def add_task(tasks):
    desc =input("Add a task: \n").strip()
    priority = input("Enter a level of priority for this task: \n(low/medium/high)").strip().lower()
    task = {"desc":desc,"priority":priority}
    tasks.append(task)
    print("Task added!")
    return tasks

def view_tasks(tasks):
    print(tasks)

    

def remove_task(tasks):
    input(f"Enter which task you would like to remove {tasks[0:]}")
    tasks.delete
    return tasks

def confirm_exit():
    return input("Are you sure you want to exit? (yes/no): ").strip().lower() == "yes"

if __name__ == "__main__":
    main()
