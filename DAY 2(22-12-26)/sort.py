students = [
    ("Arun", 85),
    ("Priya", 92),
    ("Kavi", 75),
    ("Ravi", 88)
]

sorted_students = sorted(students, key = lambda x:x[1])

print(sorted_students)
