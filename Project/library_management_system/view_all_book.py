def view_book():
    with open("library.txt", "r") as f:
        i = 1
        for line in f:
            data = line.strip().split(",")
            print(f"\nDetails of {i} book:")
            print("Name=", data[0])
            print("Id=", data[1])
            i += 1
