#create and write file
f=open("students.txt", "w")
f.write("Amit - 75")
f.close()
print("students added")

#append 
f= open("test.txt","a")
f.write("\n New line added!")
f.close()
print("Line added to test.txt")