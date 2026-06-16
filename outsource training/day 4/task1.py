 
list1= ["apple", "banana", "mango","orange", "grapes"]
print(list1[::2])
list1.append("pineapple")
list1.remove("banana")
print(list1)

#2  (wrong)
tuple1=("name","Age","City","course")
data=("Rahul", 20, "Pune", "Python")
print(tuple1, data)

# #3
set={"rahul","priya","rahul","rohar","priya","sneha"}
set.add("amit")
set.remove("rohar")
print(set)

#4 
dict ={
    'rahul':85,
    "priya":90,
    'rohar':65
} 

for i in dict:
    if dict[i] >75:
        print(f"{dict[i]} ->pass")
    else:
        print(f"{dict[i]} ->pass")       