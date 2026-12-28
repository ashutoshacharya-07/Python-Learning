# Write a list comprehension to print a list which contain the multiplication table of user entered 
# number.

num=int(input("Enter a number: "))

myList=[num*i for i in range(1,11)]
print(myList)