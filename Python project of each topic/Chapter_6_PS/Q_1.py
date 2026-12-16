# Write a program to enter the marks of student and check whether
# student passed or failed the exam by asking user to enter marks in 3 subject

m1=int(input("Enter marks of first sub: "))

m2=int(input("Enter marks of second sub: "))

m3=int(input("Enter marks of third sub: "))


percent=100* (m1+m2+m3)/300

if(percent>=40):
    print("you are passed.")

else:
    print("You are fail")