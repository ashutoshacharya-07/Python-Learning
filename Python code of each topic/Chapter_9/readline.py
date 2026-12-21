with open("new1.txt","r") as f:
    str1= f.readline()          # it will print the first line only
    print(str1)
    str2= f.readline()
    print(str2)               #it will print the second line only and like this we have to do for each 
                            # line to print the each line
    # we can do at once using readline using loop
print("Using the loop :")
with open("new1.txt","r") as f:
    line=f.readline()
    while(line != ""):
        print(line)
        line=f.readline()
