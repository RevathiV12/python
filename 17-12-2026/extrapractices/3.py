n = int(input())

for r in range(1, n + 1):
    row = []
    for c in range(1, n + 1):
        if r == 1 or r == n or c == 1 or c == n:
            row.append(str(c))
        else:
            row.append(".")
    print(" ".join(row))
