def add_Details():
    n = int(input("Enter number of books you want to enter: "))
    for i in range(1, n + 1):
        name = input(f"Enter name of {i} book: ")
        id = int(input(f"Enter id of {i} book: "))
        with open("library.txt", "a") as f:
            f.write(name)
            f.write(",")
            f.write(str(id))
            f.write("\n")
