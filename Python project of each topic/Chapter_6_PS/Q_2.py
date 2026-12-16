# Write a program to find whether the given username contains character less than 10 or not 

username= input("Enter an username: ")

length= len(username)
if(length<10):
    print("It contains less than 10 character.")

elif(length>10):
    print("It contains more than 10 character.")

else:
    print("It contains exactly 10 character.")
