'''P2 – Fibonacci Generator

Create a generator function named fibonacci().

Requirements:
1. Accept the number of terms.
2. Generate the Fibonacci sequence using yield.
3. Use two variables to maintain the previous numbers.
4. Generate exactly the requested number of terms.'''

def fibonacci(N):
    a = 0
    b = 1
    for j in range(N):
        yield a
        a,b = b,a+b

for i in fibonacci(7):
    print(i,end=" ")