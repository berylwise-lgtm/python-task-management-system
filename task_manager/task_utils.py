from .validation import validate_task_title, validate_task_description, validate_due_date

tasks = []


# 1. Add a task
def add_task(title, description, due_date):
    if not validate_task_title(title):
        print("Invalid task title.")
        return

    if not validate_task_description(description):
        print("Invalid task description.")
        return

    if not validate_due_date(due_date):
        print("Invalid due date. Use YYYY-MM-DD.")
        return

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


# 2. Mark a task as complete
def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task number.")


# 3. View pending tasks
def view_pending_tasks(tasks=tasks):
    pending_tasks = [task for task in tasks if not task["completed"]]

    if not pending_tasks:
        print("No pending tasks.")
        return

    for index, task in enumerate(tasks):
        if not task["completed"]:
            print(f"{index + 1}. {task['title']} - {task['description']} (Due: {task['due_date']})")


# 4. Calculate progress
def calculate_progress(tasks=tasks):
    if not tasks:
        progress = 0
    else:
        completed_tasks = sum(1 for task in tasks if task["completed"])
        progress = (completed_tasks / len(tasks)) * 100

    return progress