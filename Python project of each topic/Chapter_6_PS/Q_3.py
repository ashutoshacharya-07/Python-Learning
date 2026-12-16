# Detect the spam word from the message enter from the user 

p1= "you won an iphone!"
p2= "Cick this "
p3= "Subscribe"
p4= "Buy now"

message= input("Enter an message:")

if((p1 in message)or (p2 in message)or(p3 in message)or (p4 in message) ):
    print("This is a spam !!")

else:
    print("This is not a spam.")
    