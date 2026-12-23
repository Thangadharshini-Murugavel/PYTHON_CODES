list1 = [6,5,7,8,2,1]

largest = 0
second_largest = 0

for num in list1:
    if num>largest:
        second_largest = largest
        largest = num
    elif num<largest and num>second_largest:
        second_largest = num


print("Largest number : ",largest)
print("Second Largest number : ",second_largest)
