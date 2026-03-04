tasks = []

while True:
    print("\n       To-Do list menu    ")
    print("1. add task")
    print("2. view task")
    print("3. delete task")
    print("4. exit")

    choice = input("Enter your choise: ")

    # add task
    if choice == "1":
        task = input("Enter new task: ")
        tasks.append(task)
        print("Task added successfully")

    # view task
    elif choice == "2":
        if len(tasks) == 0:
            print("no task is available")
        else: 
            print("\nYours task: ")
            for i, task in enumerate(tasks, start=1):
                print(i, "." , task)

    # delete task
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to delete.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(i, ".", task)

            number = int(input("Enter task number to delete: "))

            if 1 <= number <= len(tasks):
                removed_task = tasks.pop(number - 1)
                print(f"'{removed_task}' deleted successfully!")
            else:
                print("Invalid task number.")

    # Exit
    elif choice == "4":
        print("Exiting program... Goodbye!")
        break

    else:
        print("Invalid choice. Try again.") 
