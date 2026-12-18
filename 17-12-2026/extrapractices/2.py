goal = int(input())
days = int(input())

balance = 0
days_used = 0

for d in range(days):
    deposit = int(input())
    balance += deposit
    days_used += 1
    if balance >= goal:
        break

if balance >= goal:
    status = "Goal reached"
else:
    status = "Goal not reached"

print(f"Days used = {days_used}, Balance = {balance}, {status}")
