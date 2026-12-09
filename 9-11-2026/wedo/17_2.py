n = int(input())

for i in range(1, n + 1):
    # Print leading spaces
    for s in range(n - i):
        print(" ", end="")
        
    # Print stars and hollow inside
    for j in range(1, 2 * i):
        if i == n or j == 1 or j == 2 * i - 1:
            print("*", end="")
        else:
            print(" ", end="")
            
    print()
