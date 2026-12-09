s1 = int(input())
s2 = int(input())
s3 = int(input())

if s1 < 40 or s2 < 40 or s3 < 40:
    print("Not qualified")
else:
    avg = (s1 + s2 + s3) / 3
    print(f"{avg:.2f}")
    
    if avg >= 85:
        print("Gold")
    elif avg >= 70:
        print("Silver")
    else:
        print("Bronze")
