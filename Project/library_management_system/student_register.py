def register():
    name = input("Enter name of student:")
    roll = int(input("Enter roll of student:"))
    found = False
    with open("student.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            data = line.strip().split(",")
            if data[0].strip().lower() == name.strip().lower() and int(data[1].strip()) == roll:
                found = True
    if found:
        print("The student is already registered.")
    else:
        print("The student is not registered.")
        status = input(
            "Do you want to register the student ? (yes or no): "
        )
        if status.strip().lower() =="yes".strip().lower():
            with open("student.txt", "a") as f:
                f.write(name)
                f.write(",")
                f.write(str(roll))
                f.write("\n")
            print("The student is successfully registered.")
        else:
            print("Thank you!")