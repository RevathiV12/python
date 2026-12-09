age = int(input())
size = int(input())

if age < 5:
    category = "Free"
    rate = 0
elif age <= 12:
    category = "Child"
    rate = 60
elif age <= 59:
    category = "Adult"
    rate = 100
else:
    category = "Senior"
    rate = 70

total = size * rate

if size >= 5 and total >= 300:
    total = total - 50

print(category)
print(total)
