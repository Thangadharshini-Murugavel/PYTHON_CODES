name = input("Enter your name : ")
age = int(input("Enter your age : "))
m1 = float(input("Enter your Tamil Mark   : "))
m2 = float(input("Enter your English Mark : "))
m3 = float(input("Enter your Maths Mark   : "))

total_marks = m1+m2+m3
print(total_marks)

avg_marks = total_marks/3
print(avg_marks)

print()
print("=================================")
print("       Student Details")
print("=================================")
print(f"Student name : {name}\nStudent age : {age}\nTamil Mark : {m1}\nEnglish Mark : {m2}\nMaths Mark : {m3}\nTotal marks : {total_marks}\nAverage marks : {avg_marks}")