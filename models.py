class Task:
    def __init__(self, name, status="in progress", deadline=None, priority="low"):
        self.name = name
        self.status = status
        self.deadline = deadline
        self.priority = priority

    def to_dict(self):
        return {
            "name": self.name,
            "status": self.status,
            "deadline": self.deadline,
            "priority": self.priority,
        }

    @staticmethod
    def from_dict(data):
        return Task(
            name=data["name"],
            status=data.get("status", "новая"),
            deadline=data.get("deadline"),
            priority=data.get("priority", "low"),
        )

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task: Task):
        self.tasks.append(task)

    def list_tasks(self):
        for t in self.tasks:
            print(f"{t.name} — {t.status} (priority: {t.priority}) / deadline(D): {t.deadline}")
        leave = input("Enter any character to exit: ")

    def update_task(self, name, new_status=None, new_deadline=None, new_priority=None):
        for t in self.tasks:
            if t.name == name:
                if new_status:
                    t.status = new_status
                if new_deadline:
                    t.deadline = new_deadline
                if new_priority:
                    t.priority = new_priority
                print(f"Task {name} updated!")
                return
        print(f"Task {name} not found.")

    def delete_task(self, name):
        for t in self.tasks:
            if t.name == name:
                self.tasks.remove(t)
                print(f"Task {name} deleted!")
                return
        print(f"Task {name} not found.")

    def mark_in_progress(self, name):
        for t in self.tasks:
            if t.name == name:
                t.status = "in progress"
                print(f"Task {name} marked as in progress!")
                return
        print(f"Task '{name}' not found.")

    def mark_done(self, name):
        for t in self.tasks:
            if t.name == name:
                t.status = "done"
                print(f"Task {name} marked as done!")
                return
        print(f"Task '{name}' not found.")

    def list_mark(self, status):
        for t in self.tasks:
            if t.status == status:
                print(f"{t.name} — {t.status} (priority: {t.priority}) / deadline(D): {t.deadline}")
        leave = input("Enter any character to exit: ")