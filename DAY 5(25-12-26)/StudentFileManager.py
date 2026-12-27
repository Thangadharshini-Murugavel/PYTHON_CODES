'''P5 – Student File Manager
Difficulty: Easy–Intermediate

Create a program to store and display student details using a context manager.

Requirements:
1. Open student.txt using with.
2. Get student name, course and marks from the user.
3. Write the details into the file.
4. Open the same file again using with in read mode.
5. Read and display all details.
6. Do not use manual close().'''

with open("student.txt", "w") as file:
    a = input("Enter your   name: ")
    b = input("Enter your course: ")
    c = int(input("Enter your mark: "))
    file.write("name: "+a)
    file.write("\ncourse: "+b)
    file.write("\nmark: "+str(c))

with open("student.txt", "r") as file:
     data = file.read()

print("\nStudent Details:")
print(data)