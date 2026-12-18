# 
# 1 for rock
# 2 for paper
# 3 for scissor



import random

computer= random.choice([1,2,3])
dict={"r":1, "p":2, "s":3}
reverseDict= {1:"r", 2:"p", 3:"s"}
you= input("Enter your choice from (r,p,s):")
print("Your choice is : ", you)
yours= dict[you]
print("Computer choose: ", reverseDict[computer])

if(computer==yours):
    print("Its draw!")

else:
    if(computer==1 and yours==2):
        print("You win!")
    elif(computer==1 and yours==3):
        print("You loose!")
    elif(computer==2 and yours==1):
        print("You loose!")
    elif(computer==2 and yours==3):
        print("You Win!")
    elif(computer==3 and yours==1):
        print("You Win!")
    elif(computer==3 and yours==2):
        print("You loose!")

    else:
        print("Something went wrong.")
