n = int(input())
best_digit = 0
max_count = 0
for candidate in range(10):
    count = 0
    if n == 0 and candidate == 0:
        count = 1
    else:
        temp = n
        while temp > 0:
            if temp % 10 == candidate:
                count += 1
            temp //= 10
    if count > max_count:
        max_count = count
        best_digit = candidate
print(f"Digit = {best_digit}; Occurrences = {max_count}")
