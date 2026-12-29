# Write a  program to input the name , marks and phone number of student and format it 

name= input("Enter your name:")
marks= float(input("Enter marks :"))
number= int(input("Enter your phone number:"))

details= "The name of student is {}, his marks is {} and phone number is {}".format(name,marks,number)
print(details)