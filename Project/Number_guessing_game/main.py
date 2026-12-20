# Number guessing game
import random
compChoice = int(random.choice(range(1,101)))
attempt= 1

num= int(input("Guess a number from 1 to 100: "))
if(num >= 1 and num <= 100):
    if(compChoice==num):
       print("You guessed succesfully!!")

    else:
      while compChoice != num:
          if(compChoice > num):
           print("Higher")
          elif(compChoice < num):
            print("Lower")
          num= int(input("Guess again:"))
          attempt +=1
          if(compChoice==num):
              print("You guessed succesfully!!")
else:
   print("Invalid choice!")
print("after ",attempt,"attempts" )