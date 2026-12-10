import csv
import os
from datetime import datetime

FILE_NAME = "tasks.csv"
FIELDS = ["Task_ID", "Title", "Category", "Priority", "Due_Date", "Status", "Hours_Spent"]

VALID_CATEGORIES = ["Academic", "Skill", "Health", "Finance", "Personal"]
VALID_PRIORITIES = ["High", "Medium", "Low"]
VALID_STATUSES = ["Pending", "In Progress", "Completed"]


def initialize_file():
    """Creates tasks.csv with headers if it does not exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def load_tasks():
    """Reads all tasks from CSV and returns a list of dictionaries."""
    initialize_file()
    tasks = []
    try:
        with open(FILE_NAME, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                tasks.append(row)
    except Exception as e:
        print(f"[Error] Could not read file: {e}")
    return tasks


def save_tasks(tasks):
    """Writes the list of task dictionaries back to CSV."""
    try:
        with open(FILE_NAME, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(tasks)
    except Exception as e:
        print(f"[Error] Could not save file: {e}")


def generate_next_id(tasks):
    """Generates a unique numeric Task ID."""
    if not tasks:
        return "101"
    max_id = max(int(task["Task_ID"]) for task in tasks)
    return str(max_id + 1)


def validate_date(date_text):
    """Validates YYYY-MM-DD format."""
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def add_task():
    """Adds a new task with input validation."""
    tasks = load_tasks()
    print("\n--- Add New Task ---")

    title = input("Enter Task Title: ").strip()
    if not title:
        print("[Error] Task title cannot be empty.")
        return

    print(f"Categories: {', '.join(VALID_CATEGORIES)}")
    category = input("Enter Category: ").strip().title()
    if category not in VALID_CATEGORIES:
        print(f"[Error] Invalid category. Choose from {VALID_CATEGORIES}.")
        return

    print(f"Priorities: {', '.join(VALID_PRIORITIES)}")
    priority = input("Enter Priority: ").strip().title()
    if priority not in VALID_PRIORITIES:
        print(f"[Error] Invalid priority. Choose from {VALID_PRIORITIES}.")
        return

    due_date = input("Enter Due Date (YYYY-MM-DD): ").strip()
    if not validate_date(due_date):
        print("[Error] Invalid date format. Use YYYY-MM-DD (e.g., 2026-12-20).")
        return

    try:
        hours = float(input("Enter Hours Spent so far (0 if not started): ").strip())
        if hours < 0:
            print("[Error] Hours spent cannot be negative.")
            return
    except ValueError:
        print("[Error] Invalid input. Hours must be a number.")
        return

    new_task = {
        "Task_ID": generate_next_id(tasks),
        "Title": title,
        "Category": category,
        "Priority": priority,
        "Due_Date": due_date,
        "Status": "Pending",
        "Hours_Spent": str(round(hours, 2))
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print(f"[Success] Task '{title}' added with ID {new_task['Task_ID']}.")


def display_tasks(task_list=None):
    """Displays tasks in a clean formatted table."""
    tasks = task_list if task_list is not None else load_tasks()
    if not tasks:
        print("\n[Info] No tasks found.")
        return

    print("\n" + "=" * 95)
    print(f"{'ID':<5} | {'Title':<30} | {'Category':<10} | {'Priority':<8} | {'Due Date':<10} | {'Status':<11} | {'Hours':<5}")
    print("=" * 95)
    for t in tasks:
        title_short = (t["Title"][:27] + "...") if len(t["Title"]) > 30 else t["Title"]
        print(f"{t['Task_ID']:<5} | {title_short:<30} | {t['Category']:<10} | {t['Priority']:<8} | {t['Due_Date']:<10} | {t['Status']:<11} | {t['Hours_Spent']:<5}")
    print("=" * 95)


def update_task():
    """Updates status, priority, or hours spent for an existing task."""
    tasks = load_tasks()
    display_tasks(tasks)
    if not tasks:
        return

    task_id = input("\nEnter Task ID to update: ").strip()
    for task in tasks:
        if task["Task_ID"] == task_id:
            print(f"Updating: {task['Title']} (Current Status: {task['Status']}, Hours: {task['Hours_Spent']})")
            print(f"Valid Statuses: {', '.join(VALID_STATUSES)}")
            new_status = input("Enter New Status (leave blank to keep current): ").strip().title()
            if new_status:
                if new_status not in VALID_STATUSES:
                    print("[Error] Invalid status.")
                    return
                task["Status"] = new_status

            new_hours = input("Enter Updated Total Hours Spent (leave blank to keep current): ").strip()
            if new_hours:
                try:
                    hours_val = float(new_hours)
                    if hours_val < 0:
                        print("[Error] Hours cannot be negative.")
                        return
                    task["Hours_Spent"] = str(round(hours_val, 2))
                except ValueError:
                    print("[Error] Invalid number for hours.")
                    return

            save_tasks(tasks)
            print(f"[Success] Task ID {task_id} updated successfully.")
            return

    print(f"[Error] Task ID '{task_id}' not found.")


def delete_task():
    """Deletes a task by Task ID."""
    tasks = load_tasks()
    display_tasks(tasks)
    if not tasks:
        return

    task_id = input("\nEnter Task ID to delete: ").strip()
    updated_tasks = [t for t in tasks if t["Task_ID"] != task_id]

    if len(updated_tasks) == len(tasks):
        print(f"[Error] Task ID '{task_id}' not found.")
    else:
        save_tasks(updated_tasks)
        print(f"[Success] Task ID {task_id} deleted.")


def search_tasks():
    """Searches tasks by keyword in title or category."""
    tasks = load_tasks()
    if not tasks:
        print("\n[Info] No tasks available to search.")
        return

    keyword = input("\nEnter keyword (Title or Category) to search: ").strip().lower()
    if not keyword:
        print("[Error] Search keyword cannot be empty.")
        return

    results = [
        t for t in tasks
        if keyword in t["Title"].lower() or keyword in t["Category"].lower()
    ]
    print(f"\nSearch Results for '{keyword}':")
    display_tasks(results)