numbers = [10, 20, 4, 45, 99]
largest = numbers[0]
second_largest = numbers[1]
for num in numbers:
    if num > largest:
        largest = num
for num in numbers:
    if num > second_largest and num < largest:
        second_largest = num
print("Second largest number is:", second_largest)
