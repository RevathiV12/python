scores = [70, -1, 90, 70, 90, 101, 85]
valid = []
for s in scores:
    if s >= 0 and s <= 100:
        valid.append(s)
unique = []
for s in valid:
    if s not in unique:
        unique.append(s)
unique.sort()
print("Valid:", valid)
print("Largest:", unique[-1])
print("Runner-up:", unique[-2])
