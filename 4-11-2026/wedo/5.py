
GOAL_SQUARE = 100
player_position = 97
computer_position = 92
winner = None
player_roll = int(input())
candidate_position = player_position + player_roll

if candidate_position <= GOAL_SQUARE:
    player_position = candidate_position
    if player_position == GOAL_SQUARE:
        winner = "Maya"
else:
    print("Overshoot! Position remains unchanged.")
print((player_position, computer_position))


    computer_roll = int(input())
    candidate_position = computer_position + computer_roll
    if candidate_position <= GOAL_SQUARE:
        computer_position = candidate_position
        if computer_position == GOAL_SQUARE:
            winner = "Computer"
    print((player_position, computer_position))
else:
    print(f"{winner} wins!")
