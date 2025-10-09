from datetime import datetime
import os
import json

from task_cli.task import Task

TASKS_FILE = "/Users/gowthamravella/Desktop/task-cli/src/task_cli/tasks.json"

class TaskManager:

    def __init__(self):
        self.tasks = []

    def add_task(self, description):
        task_id = self.get_next_id()
        now = datetime.now().isoformat()
        task = Task(id=task_id, description=description, status='todo', createdAt=now, updatedAt=now)
        self.tasks.append(task)
        self.save_tasks_to_file()
        print(f"Task added successfully (ID:{task_id})")
    
    def get_next_id(self):
        if not self.tasks:
            return 1
        return max(task.id for task in self.tasks) + 1

    def update_task(self, task_id, description):
        task = self.find_task(task_id)
        if task:
            task.description = description.strip()
            task.updatedAt = datetime.now().isoformat()
            print(f"Task {task_id} has been updated")
            return True
        print(f"Task { task_id} not found")
        return False

    def delete_task(self, task_id):
        task = self.find_task(task_id)
        if task:
            self.tasks.remove(task)
            print(f"Task {task_id} deleted.")
            return True
        print(f"Task {task_id} not found.")
        return False

    def mark_in_progress(self, task_id):
        task = self.find_task(task_id)
        if task:
            task.status = "in-progress"
            task.updatedAt = datetime.now().isoformat()
            print(f"Task {task_id} is in progress now")
            return True
        return False

    def mark_done(self, task_id):
        task = self.find_task(task_id)
        if task:
            task.status = "done"
            task.updatedAt = datetime.now().isoformat()
            print(f"Kudos on completing your task!!")
            return True
        return False

    def list_tasks(self, status=None):
        if status:
            return [task for task in self.tasks if task.status == status]
        return self.tasks
    
    def find_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def load_tasks_from_file(self):
        if os.path.exists(TASKS_FILE):
            with open(TASKS_FILE, "r") as f:
                data = json.load(f)
                self.tasks = [Task.from_dict(item) for item in data]

    def save_tasks_to_file(self):
        with open(TASKS_FILE, "w") as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent = 2)
