secret = 27
attempts = 5
while attempts > 0:
    guess = int(input())
    if guess == secret:
        print("Correct")
        break
    elif guess > secret:
        print("Too High")
    else:
        print("Too Low")
    attempts -= 1
if attempts == 0:
    print("Game Over")