marks = [51,43,45,56,75]

myiter = iter(marks)

try:
    while True:
        m = next(myiter)
        print(m)

except StopIteration:
    print("All students displayed!")




