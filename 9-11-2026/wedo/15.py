weight = float(input())
fragile = int(input())

if weight > 20:
    print("Rejected")
else:
    if fragile == 1:
        print("Padded packaging")
    else:
        print("Standard packaging")
