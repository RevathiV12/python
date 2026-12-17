n = int(input())
divisor_sum = 0
for i in range(1, n):
    if n % i == 0:
        divisor_sum += i
if divisor_sum == n:
    print("Perfect number")
else:
    print("Not a perfect number")
