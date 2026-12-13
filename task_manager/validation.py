
from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str):
        raise ValueError("Task title must be text.")

    if len(title) == 0:
        raise ValueError("Task title cannot be empty.")

    if len(title.strip()) == 0:
        raise ValueError("Task title cannot contain only spaces.")

    return True


def validate_task_description(description):
    if not isinstance(description, str):
        raise ValueError("Task description must be text.")

    if len(description) == 0:
        raise ValueError("Task description cannot be empty.")

    if len(description.strip()) == 0:
        raise ValueError("Task description cannot contain only spaces.")

    return True


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True

    except (ValueError, TypeError):
        raise ValueError("Invalid due date. Use YYYY-MM-DD.")
