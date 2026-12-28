# Write a program to print the thirs, fourth and seventh item of the list using enumerate function

myList= [4,5,6,7,8,9,0,1,2]

for index, value in enumerate(myList):
    if(index==2 or index==3 or index==6):
       print( value)