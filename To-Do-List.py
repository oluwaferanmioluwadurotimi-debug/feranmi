tasks = []

def actions():
    print("\n--- TO-DO LIST ---")
    print("1. Add tasks")
    print("2. View tasks")
    print("3. Remove tasks")
    print("4. Exit")

valid_options = ["1","2","3", "4"]

actions()
choice = input("Choose an option: ").strip()

while True:
    if choice not in valid_options:
        print("Invalid Actions, please choose 1, 2, 3 or 4.")
        choice = input("Choose an option: ").strip()
        continue

    elif choice == "1":
        print("Add Task")
        task = input("Enter a task: ")
        tasks.append(task)

    elif choice == "2":
        for number, task in enumerate(tasks, 1):
            print(f"{number}. {task}")

    elif choice == "3":
        print(tasks)
        number = int(input("Enter task number to remove: "))
        tasks.pop(number-1)

    elif choice == "4":
        print("Goodbye!")
        break
          
    actions()
    choice = input("Choose an option: ").strip()



    