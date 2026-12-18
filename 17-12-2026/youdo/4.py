def get_valid_roll():
    while True:
        roll = int(input("Enter dice roll (1-6): "))
        if 1 <= roll <= 6:
            return roll
        print("Invalid roll! Enter a number between 1 and 6.")

# Testing with Case 7 (1) and Case 8 (6)
def is_valid_roll(roll):
    return 1 <= roll <= 6

print("Case 7 (entry 1):", is_valid_roll(1), "-> valid integer 1")
print("Case 8 (entry 6):", is_valid_roll(6), "-> valid integer 6")
