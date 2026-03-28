students = []

while True:
    print("\n1.Add 2.View 3.Search 4.Delete 5.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        students.append(name)

    elif choice == "2":
        print(students)

    elif choice == "3":
        search = input("Enter name: ")
        if search in students:
            print("Found")
        else:
            print("Not Found")

    elif choice == "4":
        delete = input("Enter name: ")
        if delete in students:
            students.remove(delete)

    elif choice == "5":
        break