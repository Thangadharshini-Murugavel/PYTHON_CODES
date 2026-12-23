'''1. Accepts student name and roll number.
2. Accepts marks in five subjects.
3. Calculates total marks.
4. Calculates average marks.
5. Calculates percentage.
6. Displays PASS if all five subjects have marks of at least 35; otherwise displays FAIL.
7. Displays the complete result using f-strings.
8. Displays the data types of all input variables after conversion.'''

name = input("Enter your Name: ")
roll_no = int(input("Enter your Rollno: "))
m1 = int(input("Enter your Mark - 1 : "))
m2 = int(input("Enter your Mark - 2 : "))
m3 = int(input("Enter your Mark - 3 : "))
m4 = int(input("Enter your Mark - 4 : "))
m5 = int(input("Enter your Mark - 5 : "))

total_marks = m1+m2+m3+m4+m5
avg_marks = total_marks/5
total_percentage = total_marks/500 * 100


print("=============================================")
print("               STUDENT RESULTS")
print("=============================================")
print()

if m1>=35 and m2>=35 and m3>=35 and m4>=35 and m5>=35 :
    print("RESULT: PASS")
else:
    print("RESULT: FAIL")

print(f"Total Marks : {total_marks}\nAverage Marks : {avg_marks}\nTotal Percentage : {total_percentage}")



