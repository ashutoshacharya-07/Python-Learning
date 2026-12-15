# create an empty dictionary and allow four friends to enter their favourite language as value 
# use a keys as their names. Assume that their names are unique

fav= {}
name=input("Enter name :")
lang=input("Enter language:")
fav.update({name:lang})
name=input("Enter name :")
lang=input("Enter language:")
fav.update({name:lang})
name=input("Enter name :")
lang=input("Enter language:")
fav.update({name:lang})
name=input("Enter name :")
lang=input("Enter language:")
fav.update({name:lang})
print(fav)