pos1 = 0
pos2 = 0
turn = 1

while True:
    roll = int(input())

    # Invalid roll: same player retries without printing or switching turns
    if roll < 1 or roll > 6:
        continue

    if turn == 1:
        if pos1 == 0:
            if roll == 1:
                pos1 = 1
        elif pos1 + roll <= 30:
            pos1 += roll

        print(f"Positions: {pos1}, {pos2}")

        if pos1 == 30:
            print(f"Final positions: {pos1}, {pos2}. Winner: Player 1.")
            break
        turn = 2
    else:
        if pos2 == 0:
            if roll == 1:
                pos2 = 1
        elif pos2 + roll <= 30:
            pos2 += roll

        print(f"Positions: {pos1}, {pos2}")

        if pos2 == 30:
            print(f"Final positions: {pos1}, {pos2}. Winner: Player 2.")
            break
        turn = 1
