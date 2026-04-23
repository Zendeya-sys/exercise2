
import json
import os

class TodoApp:
    def __init__(self, filename='tasks.json'):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                return json.load(f)
        return []

    def save_tasks(self):
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f, indent=4)

    def add_task(self, task_name):
        self.tasks.append({"name": task_name, "done": False})
        self.save_tasks()

    def view_tasks(self):
        for i, task in enumerate(self.tasks, 1):
            status = "✔" if task['done'] else "✘"
            print(f"{i}. [{status}] {task['name']}")

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
            self.save_tasks()

    def mark_completed(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]['done'] = True
            self.save_tasks()




def main():
    app = TodoApp()
    while True:
        print("\n--- TODO MENU ---")
        print("1. Add 2. View 3. Delete 4. Complete 5. Exit")
        choice = input("Choice: ")
        
        if choice == '1':
            app.add_task(input("Enter task: "))
        elif choice == '2':
            app.view_tasks()
        elif choice == '3':
            app.delete_task(int(input("Task number to delete: ")) - 1)
        elif choice == '4':
            app.mark_completed(int(input("Task number to complete: ")) - 1)
        elif choice == '5':
            break

if __name__ == "__main__":
    main()

