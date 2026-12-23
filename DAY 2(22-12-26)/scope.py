global x 
x = 100

def var():
    x = 50
    return x

print("It is global variable value : ",x)
print("It is local variable value : ",var())