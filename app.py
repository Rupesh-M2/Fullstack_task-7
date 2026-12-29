def show_tasks(tasks):
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t}")

if __name__ == "__main__":
    tasks = ["Learn Git", "Finish Lab 4"]
    show_tasks(tasks)
