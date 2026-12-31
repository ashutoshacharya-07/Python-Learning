def issue():
    book_name = input("Enter the name of book you need:")

    found = False
    with open("library.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            name = line.strip().split(",")

            if name[0].strip().lower() == book_name.strip().lower():
                found = True

    if found:
        print("The book is available. ")
        x = input("Do you want to issue this book (yes/no):  ")
        if x.strip().lower() == "yes".strip().lower():
            stu_name = input("Enter name of student: ")
            stu_roll = int(input("Enter roll of student: "))
            stu_found = False
            with open("student.txt", "r") as f:
                lines = f.readlines()
                for line in lines:
                    data = line.strip().split(",")
                    if stu_name.strip().lower() == data[
                        0
                    ].strip().lower() and stu_roll == int(data[1]):
                        stu_found = True
            if stu_found:
                with open("issue.txt", "a") as f:
                    f.write(stu_name)
                    f.write(",")
                    f.write(book_name)
                    f.write("\n")
                    print(
                        f"The book : {book_name} is issued successfully to the name: {stu_name}"
                    )
            else:
                print("The student is not registerd yet, go through the step 5.")
        else:
            print("Thank you !")
    else:
        print("The book is not available. ")

issue()