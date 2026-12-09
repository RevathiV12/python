rows = int(input())
cols = int(input())

for r in range(rows):
    for c in range(cols):
        if (r + c) % 2 == 0:
            print(1, end="")
        else:
            print(0, end="")
    print()
