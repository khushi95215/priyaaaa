class Task:
    def __init__(self, title):
        # Store task title and initial status
        self.title = title
        self.is_done = False

    def mark_done(self):
        # Mark task as completed
        self.is_done = True

    def __str__(self):
        status = "Done" if self.is_done else "Pending"
        return f"[{status}] {self.title}"


class TaskManager:
    def __init__(self):
        # Hold Task objects in a list
        self.tasks = []

    def add_task(self, title):
        try:
            if not title.strip():
                raise ValueError("Task title cannot be empty.")
            task = Task(title.strip())
            self.tasks.append(task)
            print(f"Added task: {task.title}")
        except ValueError as e:
            print(f"Error: {e}")

    def complete_task(self, index):
        try:
            # Convert 1-based user index to 0-based list index
            task = self.tasks[index - 1]
            task.mark_done()
            print(f"Completed: {task.title}")
        except IndexError:
            print("Invalid task number.")

    def show_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return
        for i, task in enumerate(self.tasks, start=1):
            print(f"{i}. {task}")


manager = TaskManager()
manager.add_task("Finish OOP notes")
manager.add_task("Submit lab file")
manager.complete_task(1)
manager.show_tasks()