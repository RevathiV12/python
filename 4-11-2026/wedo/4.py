
GOAL_SQUARE = 100
player_position = 97
computer_position = 92
player_roll = int(input())
candidate_position = player_position + player_roll

if candidate_position <= GOAL_SQUARE:
    player_position = candidate_position
else:
    print("Overshoot! Position remains unchanged.")
print((player_position, computer_position))
