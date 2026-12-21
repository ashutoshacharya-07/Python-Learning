# writing in the file 
str= "Hello World!"
f= open("new.txt","w")
f.write(str)
f.close()

# now reading from file 

f= open("new.txt","r")
read= f.read()
print(read)

f.close()