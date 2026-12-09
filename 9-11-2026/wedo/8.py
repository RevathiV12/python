age = int(input())
badge = int(input())
if badge != 1:
    print("Badge required")
else:
    if age >= 18:
        print("Access granted")
    else:
        print("Age requirement not met")
