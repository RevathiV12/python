n = int(input())

total_fees = 0
capped_vehicles = 0

for i in range(n):
    hours = int(input())

    if hours <= 2:
        fee = 30
    elif hours <= 5:
        fee = 30 + (hours - 2) * 10
    else:
        fee = 60 + (hours - 5) * 20

    if fee > 120:
        capped_vehicles += 1
        fee = 120

    total_fees += fee

print(f"Total fees = Rs {total_fees}, Capped vehicles = {capped_vehicles}")
