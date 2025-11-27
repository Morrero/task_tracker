import json
from models import Task

def save_task(tasks, filename="tasks.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump([t.to_dict() for t in tasks], f,ensure_ascii=False, indent=4)

def load_tasks(filename="tasks.json"):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
            return [Task.from_dict(d) for d in data]
    except FileNotFoundError:
        return []