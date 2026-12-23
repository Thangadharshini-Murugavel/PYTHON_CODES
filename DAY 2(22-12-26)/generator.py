def check_even():
    for num in range(1, 21):
        if num % 2 != 0:
            yield num

for n in check_even():
    print(n)