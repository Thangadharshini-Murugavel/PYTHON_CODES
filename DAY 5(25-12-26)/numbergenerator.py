'''P1 – Number Generator

Create a generator function named number_generator().

Requirements:
1. Accept a number N.
2. Generate numbers from 1 to N.
3. Use yield.
4. Display the generated values using a loop.'''

def number_generator(N):
    for i in range(1,N+1):
        yield i

for value in number_generator(6):
    print(value)
