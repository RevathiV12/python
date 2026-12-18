while True:
    print("1. Hours to minutes")
    print("2. Minutes to seconds")
    print("3. Seconds to minutes and seconds")
    print("4. Exit")

    choice = int(input())

    if choice == 4:
        break

    if choice < 1 or choice > 4:
        print("Invalid choice")
        continue

    while True:
        val = int(input())
        if 0 <= val <= 10000:
            break
        print("Invalid value")

    if choice == 1:
        print(f"{val * 60} minutes")
    elif choice == 2:
        print(f"{val * 60} seconds")
    elif choice == 3:
        mins = val // 60
        secs = val % 60
        print(f"{mins} minutes and {secs} seconds")
