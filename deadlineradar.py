from datetime import datetime, date


# Each task has a title, subject, due date and completion status.
class Task:
    def __init__(self, title, subject, due_date, status="Pending"):
        self.title = title
        self.subject = subject
        self.due_date = due_date
        self.status = status


# Read saved tasks from the text file when the program starts.
def load_tasks():
    tasks = []

    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                details = line.strip().split("|")

                if len(details) == 4:
                    task = Task(details[0], details[1], details[2], details[3])
                    tasks.append(task)

    except FileNotFoundError:
        # The file is created automatically when the first task is saved.
        pass

    return tasks


# Save all tasks to the text file.
def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task.title + "|" + task.subject + "|" + task.due_date + "|" + task.status + "\n")


# Add a new task to the list.
def add_task(tasks):
    print("\n--- Add a Task ---")

    title = input("Enter task name: ").strip()
    subject = input("Enter subject: ").strip()

    if title == "" or subject == "":
        print("Task name and subject cannot be empty.")
        return

    # The | symbol separates details in the text file, so it is not allowed here.
    if "|" in title or "|" in subject:
        print("Please do not use the | symbol in the task name or subject.")
        return

    while True:
        due_date = input("Enter deadline (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(due_date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date. Please enter the date in YYYY-MM-DD format.")

    task = Task(title, subject, due_date)
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully.")


# Display every task with its number and status.
def view_tasks(tasks):
    print("\n--- All Tasks ---")

    if len(tasks) == 0:
        print("No tasks have been added yet.")
        return

    for i in range(len(tasks)):
        task = tasks[i]
        print(str(i + 1) + ". " + task.title)
        print("   Subject: " + task.subject)
        print("   Deadline: " + task.due_date)
        print("   Status: " + task.status)


# Mark a selected task as completed.
def mark_complete(tasks):
    print("\n--- Mark a Task Complete ---")
    view_tasks(tasks)

    if len(tasks) == 0:
        return

    try:
        task_number = int(input("Enter the task number to mark as complete: "))

        if task_number < 1 or task_number > len(tasks):
            print("Invalid task number.")
            return

        task = tasks[task_number - 1]

        if task.status == "Completed":
            print("This task is already completed.")
        else:
            task.status = "Completed"
            save_tasks(tasks)
            print("Task marked as completed.")

    except ValueError:
        print("Please enter a valid number.")


# Analyse pending tasks according to how many days are left.
def deadline_radar(tasks):
    print("\n--- Deadline Radar ---")

    if len(tasks) == 0:
        print("No tasks are available to analyse.")
        return

    overdue = 0
    due_today = 0
    due_soon = 0
    upcoming = 0
    completed = 0

    for task in tasks:
        if task.status == "Completed":
            completed = completed + 1
            continue

        deadline = datetime.strptime(task.due_date, "%Y-%m-%d").date()
        days_left = (deadline - date.today()).days

        if days_left < 0:
            print(task.title + " - OVERDUE (" + str(abs(days_left)) + " days late)")
            overdue = overdue + 1
        elif days_left == 0:
            print(task.title + " - DUE TODAY")
            due_today = due_today + 1
        elif days_left <= 3:
            print(task.title + " - HIGH PRIORITY (" + str(days_left) + " days left)")
            due_soon = due_soon + 1
        else:
            print(task.title + " - UPCOMING (" + str(days_left) + " days left)")
            upcoming = upcoming + 1

    print("\n--- Summary ---")
    print("Overdue tasks: " + str(overdue))
    print("Due today: " + str(due_today))
    print("Due within 3 days: " + str(due_soon))
    print("Upcoming tasks: " + str(upcoming))
    print("Completed tasks: " + str(completed))


def main():
    tasks = load_tasks()

    print("================================")
    print("       DEADLINE RADAR")
    print("================================")

    while True:
        print("\n1. Add a task")
        print("2. View all tasks")
        print("3. Mark a task as complete")
        print("4. Deadline Radar")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_complete(tasks)
        elif choice == "4":
            deadline_radar(tasks)
        elif choice == "5":
            print("Thank you for using Deadline Radar!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 5.")


if __name__ == "__main__":
    main()
