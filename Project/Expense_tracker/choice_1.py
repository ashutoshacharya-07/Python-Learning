# add expense
from data import expense
n= int(input("Enter how many expense:"))
for i in range(0,n):
    x= int(input("Enter expense amount:"))
    y= input("Enter the goods in which you made expense: ")
    expense[x]= y 
def expenseDetails():
    return expense

print("You have successfully added the details!")
