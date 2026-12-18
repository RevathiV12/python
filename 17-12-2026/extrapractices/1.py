a = int(input())
b = int(input())

even_sum = 0
odd_sum = 0

for num in range(a, b + 1):
    if num % 2 == 0:
        even_sum += num
    else:
        odd_sum += num

print(f"Even sum = {even_sum}, Odd sum = {odd_sum}")