import sys
from .task_manager import TaskManager

def main():
    args = sys.argv[1:]
    if not args:
        print("Usage: task-cli <command> [argument(s)]")
        return

    tm = TaskManager()
    tm.load_tasks_from_file()
    

    command = args[0]

    if command == "add":
        if len(args) < 2:
            print("Please provide a task description.")
            return
        tm.add_task(args[1])
    
    elif command == "update":
        if tm.update_task(int(args[1]), args[2]):
            tm.save_tasks_to_file()
    
    elif command == "delete":
        if tm.delete_task(int(args[1])):
            tm.save_tasks_to_file()
    
    elif command == "mark-in-progress":
        if tm.mark_in_progress(int(args[1])):
            tm.save_tasks_to_file()

    elif command == "mark-done":
        if tm.mark_done(int(args[1])):
            tm.save_tasks_to_file()

    elif command == "list":
        status = args[1] if len(args) > 1 else None
        tasks = tm.list_tasks(status)
        if tasks:
            for task in tasks:
                print(task)
        else:
            print(f"Nothing is in '{status}' at the moment")
    
    else:
        print(f"Unknown command: {command}")
