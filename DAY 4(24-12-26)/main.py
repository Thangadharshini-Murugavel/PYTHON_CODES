import calculator as c

a1  = int(input("Enter number1 :"))
a2  = int(input("Enter number2 :"))

print("1-Addition")
print("2-Subtraction")
print("3-Multiplication")
print("4-Divide")
choice = int(input("Enter your choice : "))

if choice == 1:
    print(c.add(a1,a2))
elif choice == 2:
    print(c.subtract(a1,a2))
elif choice == 3:
    print(c.multiply(a1,a2))
elif choice == 4:
    print(c.divide(a1,a2))
else:
    print("Invalid choice")

