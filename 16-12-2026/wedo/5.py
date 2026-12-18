first = ["Asha", "Bala", "Asha"]
second = ["Bala", "Chitra"]
everyone = []
first_only = []
second_only = []
for name in first + second:
    if name not in everyone:
        everyone.append(name)
for name in first:
    if name not in second and name not in first_only:
        first_only.append(name)
for name in second:
    if name not in first and name not in second_only:
        second_only.append(name)
print("Everyone:", everyone)
print("First-round only:", first_only)
print("Second-round only:", second_only)
