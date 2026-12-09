code = input().strip()

if code != "B" and code != "C":
    print("Invalid vehicle")
else:
    minutes = int(input())
    
    # Calculate started hours (round up any partial hour)
    hours = (minutes + 59) // 60
    
    if code == "B":
        charge = hours * 15
    else:
        charge = hours * 30
        
    print(hours)
    print(charge)
