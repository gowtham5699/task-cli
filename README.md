# task-cli
Task tracker is a project used to track and manage your tasks.

Usage: task-cli <command> [arguments]

# Adding a new task
task-cli add "Buy groceries"
# Output: Task added successfully (ID: 1)

# Updating and deleting tasks
task-cli update 1 "Buy groceries and cook dinner"
task-cli delete 1

# Marking a task as in progress or done
task-cli mark-in-progress 1
task-cli mark-done 1

# Listing all tasks
task-cli list

# Listing tasks by status
task-cli list done
task-cli list todo
task-cli list in-progress



# For instructions regarding the project, click the link below
https://roadmap.sh/projects/task-tracker