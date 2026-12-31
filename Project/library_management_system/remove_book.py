def delete():
    nam = input("Enter name of book you want to delete: ")
    with open("library.txt", "r") as f:
        lines = f.readlines()

    found = False

    with open("library.txt", "w") as f:
        for line in lines:
            data = line.strip().split(",")

            if data[0].strip().lower() == nam.strip().lower():
                found = True
            else:
                f.write(line)
    if found:
        print("The book was deleted successfully!")

    else:
        print("The book was not found")
