'''Problem 1 – Safe Calculator
- Get two numbers from the user.
- Perform division.
- Handle invalid input.
- Handle division by zero.
- Display a completion message using finally.'''

try:
    a = int(input("Enter number : "))
    b = int(input("Enter number : "))
    result = a/b

except  ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Please enter a valid number")

else:
    print("Answer : ",result)

finally:
    print("Finished")






