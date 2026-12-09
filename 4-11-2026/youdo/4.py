
GOAL_SQUARE = 100
player_position = 94
computer_position = 98

computer_roll = int(input())
candidate_position = computer_position + computer_roll

if candidate_position <= GOAL_SQUARE:
    computer_position = candidate_position
else:
    print("Overshoot! Position remains unchanged.")
print((player_position, computer_position))
