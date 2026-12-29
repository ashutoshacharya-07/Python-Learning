# Write a  program to filter number from list which are dicisible by 5

num= [5,6,7,8,9,10,15,21,25]

def div(n):
    if(n%5==0):
        return True
    else:
        return False

print(list(filter(div,num)))