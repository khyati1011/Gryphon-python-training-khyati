import json 
#python dictionary
student = {
    "name": "rahul",
    "age": 25,
    "marks": 50
}
#dictionary to Json string convertion
json_date = json.dumps(student)
print(json_date)
print(type(json_date))

#To save in json file
with open("student.json", "w") as f:
    json.dump(student,f)

print("Json file created!")    