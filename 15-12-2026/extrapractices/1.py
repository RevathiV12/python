n = int(input())
if n == 0:
    largest = 0
    smallest = 0
else:
    largest = 0
    smallest = 9
    while n > 0:
        digit = n % 10
        if digit > largest:
            largest = digit
        if digit < smallest:
            smallest = digit
        n //= 10
print(f"Largest digit = {largest}; Smallest digit = {smallest}")
