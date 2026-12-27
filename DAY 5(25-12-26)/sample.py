def count():
    return "a"

def countt():
    yield 1
    yield 2
    yield 3


result = count()
r = countt()

print(result)
print(next(r))
print(next(r))
print(next(r))

for value in countt():
    print(value)
