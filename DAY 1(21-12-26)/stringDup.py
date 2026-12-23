numbers = [1,2,2,2,3,3,4,5]

duplicates = [ ]

for num in numbers:
    if numbers.count(num) > 1 and num not in duplicates:
        duplicates.append(num)

print("Original list : ",numbers)
print("Duplicate list : ",duplicates)