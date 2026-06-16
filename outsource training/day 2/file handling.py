#create and write the file
f=open("test.txt", "w")
f.write("Hello world")
f.close()
print("file created")

#read file
f=open("test.txt", "r")
constant = f.read()
print(constant)
f.close()

#append file
f= open("test.txt","a")
f.write("\n New line added!")
f.close()