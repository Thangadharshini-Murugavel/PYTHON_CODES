'''Problem statement:

Create a Python program to store and display student information using a text file.
Requirements
1. Get student name from the user.
2. Get roll number from the user.
3. Get marks from the user.
4. Write all details into student.txt.
5. Read the file.
6. Display the stored student details.'''

f = open("student.txt", "w")

name = input("Enter your name : ")
roll_no = int(input("Enter rollno : "))
marks = int(input("Enter your mark : "))

f.write("====STUDENT DETAILS===== \n")
f.write(f"Name    : {name}\n")
f.write(f"Roll no : {roll_no}\n")
f.write(f"Marks   : {marks}\n")

f = open("student.txt", "r")

data = f.read()
print(data)

f.close()
