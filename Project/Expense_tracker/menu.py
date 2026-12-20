print("="*38)
print("\t EXPENSE TRACKER")
print("="*38)
print("1. Add expense")
print("2. View all expenses")
print("3. View total expenses")
print("4. Exit")
print("="*38)
ipt = int(input("Enter your choice: "))
while(ipt != 4):
    if(ipt==1):
      import choice_1
    elif(ipt==2):
       import choice_2
    elif(ipt==3):
       import choice_3
    ipt = int(input("Enter your choice: "))

else:
   print("Exited successfully!")
