print("=" * 10, "Library Management System", "=" * 10)
print("1. Add book")
print("2. View all book")
print("3. Remove book")
print("4. Search book")
print("5. Register Student")
print("6. Issue Book")
print("7. Return Book")
print("8. Exit")
x = int(input("\nEnter your choice: "))
while x != 8:
    match x:
        case 1:
            from add_book import add_Details

            add_Details()
        case 2:
            from view_all_book import view_book

            view_book()
        case 3:
            from remove_book import delete

            delete()
        case 4:
            from search_book import search

            search()
        case 5:
            from student_register import register

            register()
        case 6:
            from issue_book import issue
            issue()
        case 7:
            from return_book import retrn
            retrn()
        case _:
            print("Invalid choice, Try again")
    x = int(input("\nEnter your choice: "))

else:
    print("Exited sucessfully")
