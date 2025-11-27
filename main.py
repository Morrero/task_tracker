from models import Task, TaskManager
from storage import save_task,load_tasks

def main():
    manager = TaskManager()
    manager.tasks= load_tasks()

    while True:
        print(
            "1. List all tasks\n"
            "2. Add new task\n"
            "3. Update task\n"
            "4. Delete task\n"
            "5. Mark task as in progress\n"
            "6. Mark task as done\n"
            "7. List tasks that are done\n"
            "8. List tasks that are in progress\n"
            "0. Exit\n"
        )
        users_choice = int(input("Your choice? "))

        if users_choice == 0:
            save_task(manager.tasks)
            break
        elif users_choice == 1:
            manager.list_tasks()
        elif users_choice == 2:
            name = input("Enter task name: ")
            status = "in progress"
            deadline = input("Enter deadline (in days): ")
            priority = input("Enter priority(low/medium/high): ")

            task = Task(name, status, deadline, priority)
            manager.add_task(task)
        elif users_choice == 3:
            name = input("Enter task name to update: ")

            print("Leave field empty if you don't want to change it.")
            new_status = input("New status (in progress/done): ")
            new_deadline = input("New deadline (in days): ")
            new_priority = input("New priority (low/medium/high): ")

            new_status = new_status if new_status else None
            new_deadline = new_deadline if new_deadline else None
            new_priority = new_priority if new_priority else None

            manager.update_task(name, new_status, new_deadline, new_priority)
        elif users_choice == 4:
            name = input("Enter task name to delete: ")
            manager.delete_task(name)
        elif users_choice == 5:
            name = input("Enter task name to mark as in progress: ")
            manager.mark_in_progress(name)
        elif users_choice == 6:
            name = input("Enter task name to mark as done: ")
            manager.mark_done(name)
        elif users_choice == 7:
            manager.list_mark("done")
        elif users_choice == 8:
            manager.list_mark("in progress")



if __name__ == "__main__":
    main()