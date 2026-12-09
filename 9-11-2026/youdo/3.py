n = int(input())

pos_count = 0
neg_count = 0
pos_sum = 0
neg_sum = 0

for _ in range(n):
    num = int(input())
    
    if num > 0:
        pos_count += 1
        pos_sum += num
    elif num < 0:
        neg_count += 1
        neg_sum += num

print(pos_count)
print(neg_count)
print(pos_sum)
print(neg_sum)
print(n)
