'''
Create a Python list containing three student dictionaries.

Each student must have:
1. ID
2. Name
3. Age
4. Department

Tasks:
1. Display all student records.
2. Display the second student's name.
3. Display the first student's age.
4. Display the total number of students using len().

Finally, write a comment explaining the difference between
storing data in a Python list and storing data in MongoDB.
'''

students = [
    {"ID": 1, "Name": "Arun", "Age": 21,"Department": "IT"},
    {"ID": 2, "Name": "Zara", "Age": 20,"Department": "CS"},
    {"ID": 3, "Name": "Akila", "Age": 21,"Department": "AI"}  
]

print(students)
print("2nd STUDENT NAME:",students[1]["Name"])
print("1st STUDENT AGE:",students[0]["Age"])
print("Length: ",len(students))

