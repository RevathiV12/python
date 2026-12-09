
player_position = 0
computer_position = 0
player_roll = int(input())
if player_position == 0:
    candidate_position = player_position + player_roll
    if candidate_position == 1:
        player_position = candidate_position


computer_roll = int(input())


if computer_position == 0:
    candidate_position = computer_position + computer_roll
    if candidate_position == 1:
        computer_position = candidate_position

print((player_position, computer_position))
