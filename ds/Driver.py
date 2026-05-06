from Bully import Bully

process_count = int(input("Enter Number of Processes: "))
bully = Bully(process_count)
bully.intiailzeProcesses()

state = True

while state:
    print("\n1. Initialize the process")
    print("2. Bring Down process")
    print("3. Activate Process")
    print("4. Exit")
    print("5. Current Coordinator\n")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        bully.intiailzeProcesses()

    elif choice == 2:
        crash_id = int(input("Enter the process you want to crash: "))
        bully.crash(crash_id)

    elif choice == 3:
        process_id = int(input("Enter the process you want to start: "))
        bully.start(process_id)

    elif choice == 4:
        state = False
        print("Exiting the program")

    elif choice == 5:
        bully.coordinator()

    else:
        print("Invalid Input")