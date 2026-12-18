def check_prime(n):
    if n <= 1:
        print(n, "is not a prime number")
        return

    for i in range(2, n):
        if n % i == 0:
            print(n, "is not a prime number")
            return

    print(n, "is a prime number")

num = int(input("Enter a number: "))
check_prime(num)
