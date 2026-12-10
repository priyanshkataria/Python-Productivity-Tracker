from task_manager import (
    initialize_file,
    add_task,
    display_tasks,
    update_task,
    delete_task,
    search_tasks,
)
from analytics import run_productivity_analysis


def main():
    initialize_file()
    while True:
        print("\n==============================================")
        print("  PYTHON PRODUCTIVITY & TASK MANAGEMENT SYSTEM")
        print("==============================================")
        print("1. Add New Task")
        print("2. Display All Tasks")
        print("3. Update Task (Status / Hours)")
        print("4. Delete Task")
        print("5. Search Tasks")
        print("6. Analyze Productivity & Generate Charts")
        print("7. Exit")
        print("----------------------------------------------")

        try:
            choice = input("Enter your choice (1-7): ").strip()

            if choice == "1":
                add_task()
            elif choice == "2":
                display_tasks()
            elif choice == "3":
                update_task()
            elif choice == "4":
                delete_task()
            elif choice == "5":
                search_tasks()
            elif choice == "6":
                run_productivity_analysis()
            elif choice == "7":
                print("Exiting Productivity Management System. Goodbye!")
                break
            else:
                print("[Warning] Invalid choice. Please enter a number between 1 and 7.")

        except KeyboardInterrupt:
            print("\n[Info] Program interrupted by user. Exiting safely.")
            break
        except Exception as e:
            print(f"[Error] An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()