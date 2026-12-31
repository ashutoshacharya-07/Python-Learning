def retrn():

    stu_name = input("Enter your name: ")
    book_name = input("Enter book name: ")
    found = False
    with open("issue.txt", "r") as f:
        lines = f.readlines()
    with open("issue.txt", "w") as f:
        for line in lines:
            data = line.strip().split(",")
            if (
                stu_name.strip().lower() == data[0].strip().lower()
                and book_name.strip().lower() == data[1].strip().lower()
            ):
                found = True
            else:
                f.write(line)

    if found:
        print("The book is returned successfully.")
    else:
        print("There is no record that student has borrowed this book.")
