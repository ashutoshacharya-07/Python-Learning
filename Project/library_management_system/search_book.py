def search():
    nam = input("Enter name of book you searched for: ")
    found = False
    with open("library.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            data = line.strip().split(",")

            if data[0].strip().lower() == nam.strip().lower():
                found = True
    if found:
        print("The book is available!")
    else:
        print("The book is not available!")
