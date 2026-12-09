accepted = 0
total = 0
while True:
    num = int(input())
    if num == 0:
        break          
    if num < 0:
        continue       
    accepted = accepted + 1
    total = total + num
print("Accepted:", accepted)
print("Total:", total)

