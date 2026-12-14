n = int(input())
original = n             
digit_sum = 0
while n > 0:
    digit_sum += n % 10  
    n = n // 10          
if original % digit_sum == 0:
    print("Harshad number")
else:
    print("Not a Harshad number")
