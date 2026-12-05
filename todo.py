tasks = []

while True:
    choice = input("1-Add  2-Show  3-Done  4-Exit: ")
    if choice == "1":
        tasks.append(input("Task: "))
    elif choice == "2":
        for number, task in enumerate(tasks, start=1):
            print(number, task)
    elif choice == "3":
        number = input("Task number: ")
        if number.isdecimal() and 1 <= int(number) <= len(tasks):
            tasks.pop(int(number) - 1)
            print("Task done!")
        else:
            print("Invalid number")
    elif choice == "4":
        break
