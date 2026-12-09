for i in range(1,11):
    print(i)
for i in range(1,11,2):
    print(i)
for i in range(10,0,-1):
     print(i)
for i in range(10,0,2):
    print(i)
for i in range(1, 21):
    if i % 2 == 0:
        print(i)
for i in range(1,101):
    if i % 5 != 0:
         print(i)
for i in range(1,11):
    if i % 5 == 0:
       continue
     print(i)
num = int(input())
for i in range(1, 100):
    if i % 5 == num:
        break
    print(i)

i = 1
while(i<11):
    print(i)
    i = i+1
i = 1
while(i<11):
    print(i)
    i = i+2
i = 10
while(i<0):
    print(i)
    i = i-1
i = 10
while(i<0):
    print(i)
    i = i-2
i = 1
while(i%5 == 0):
    break
print(i)
num = int(input("Enter number: "))
total = 0
while num > 0:
    digit = num % 10       
    total += digit         
    num = num // 10        
print("Sum of digits:", total)





    
