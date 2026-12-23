student1= {
    "Name": "priya",
    "Rollno": 2101,
    "Age": 27,
    "Percentage": 68,
    "status": "Pass"

}

student2= {
    "Name": "riya",
    "Rollno": 2102,
    "Age": 23,
    "Percentage": 32,
    "status": "Fail"

}


student3= {
    "Name": "Tanvi",
    "Rollno": 2103,
    "Age": 21,
    "Percentage": 76,
    "status": "Pass"

}

print("STUDENT 1")
print("_________")
print("NAME :\t ",student1["Name"],"\nPERCENTAGE :\t ",student1["Percentage"])
print()

print("STUDENT 2")
print("_________")
print("NAME :\t ",student2["Name"],"\nPERCENTAGE :\t ",student2["Percentage"])
print()

print("STUDENT 3")
print("_________")
print("NAME :\t ",student3["Name"],"\nPERCENTAGE :\t ",student3["Percentage"])
print()


if student1["status"] == "Pass":
    print(student1["Name"])

if student2["status"] == "Pass":
    print(student2["Name"])

if student3["status"] == "Pass":
    print(student3["Name"])


if student1["Percentage"]>student2["Percentage"] and student1["Percentage"]>student3["Percentage"] :
    highest = student1

elif student2["Percentage"]>student3["Percentage"]:
    highest = student2

else:
    highest = student3

print("Highest Percentage:", highest["Name"])
print("Percentage:", highest["Percentage"])




