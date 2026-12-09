count = 0
total = 0

while True:
    num = int(input())
    
    if num == -1:
        break
        
    count += 1
    total += num

print(count)
print(total)
