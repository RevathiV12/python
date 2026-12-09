tens = int(input())
units = int(input())

num = tens * 10 + units
rounds = 0

while num >= 10:
    product = 1
    while num > 0:
        product = product * (num % 10)
        num = num // 10
    num = product
    rounds += 1

print(num)
print(rounds)
