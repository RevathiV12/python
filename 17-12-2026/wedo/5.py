def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def count_numbers(start, end):
    primes = 0
    composites = 0

    for num in range(start, end + 1):
        if num == 1:
            continue
        elif is_prime(num):
            primes += 1
        else:
            composites += 1

    print("Prime count:", primes)
    print("Composite count:", composites)

count_numbers(1, 10)
