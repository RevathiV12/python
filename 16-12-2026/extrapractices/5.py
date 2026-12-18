n = int(input())

# Build row sizes: [n, n-1, ..., 1, 2, ..., n]
sizes = list(range(n, 0, -1)) + list(range(2, n + 1))

for k in sizes:
    spaces = "  " * (n - k)
    left = list(range(1, k + 1))
    right = list(range(k - 1, 0, -1))
    nums = [str(x) for x in left + right]
    print(spaces + " ".join(nums))
