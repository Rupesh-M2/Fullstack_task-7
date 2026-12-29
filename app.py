def show_tasks(tasks):
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t}")

def add_task(tasks, task):
    tasks.append(task)

if __name__ == "__main__":
    tasks = ["Learn Git", "Finish Lab 4"]
    add_task(tasks, "Submit Record")
    show_tasks(tasks)
