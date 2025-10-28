# Simple CLI that welcomes the user
print("Welcome to your To-Do List!")

# Empty list to store tasks
tasks = []

# Display menu options
def menu():
    print("\nMenu:")
    print("1. View To-Do List")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

# view tasks function
def view_tasks():
    if not tasks:
        print("Your to-do list is empty.")
    else:
        print("Your To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

# Prompt user to add a new task
def add_task():
    new_task = input("What task do you want to add to your to do list?: ")
    tasks.append(new_task)
    print(f'"{new_task}" added to your to-do list.')
    print(tasks)

# Prompt user to remove a task
def remove_task():
    view_tasks()
    if tasks:
        try:
            task_num = int(input("Enter the number of the task to remove: "))
            if 1 <= task_num <= len(tasks):
                removed_task = tasks.pop(task_num - 1)
                print(f'"{removed_task}" removed from your to-do list.')
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

# Main menu loop
def main():
    while True:
        menu()
        choice = input("What would you like to do? Choose an option (1-4): ")
        if choice == '1':
            view_tasks()
        elif choice == '2':
            add_task()
        elif choice == '3':
            remove_task()
        elif choice == '4':
            print("Exiting the To-Do List. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.")

main()