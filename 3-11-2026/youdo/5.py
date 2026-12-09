GOAL_SQUARE = 100

game_title = "Snakes and Ladders"
print(game_title)
print("Two players race to square 100")

first_player_name = input("Enter the First Player: ")
second_player_name = input("Enter the Second Player: ")

print("First Player:", first_player_name)
print("Second Player:", second_player_name)

player_position = 0
computer_position = 0

player_die_value = int(input("Enter player die [1-6]: "))
print("Player roll:", player_die_value)

computer_die_value = int(input("Enter computer die [1-6]: "))
print("Computer roll:", computer_die_value)

print("Setup and rolls")
print("First Player:", first_player_name)
print("Second Player:", second_player_name)
print("Player roll:", player_die_value)
print("Computer roll:", computer_die_value)

matchup_line = "Matchup: " + first_player_name + " vs " + second_player_name
print(matchup_line)

print("Player position:", player_position)
print("Computer position:", computer_position)

print("Goal square:", GOAL_SQUARE)

print(f"Next turn: {first_player_name} (die {player_die_value})")
print(f"Following turn: {second_player_name} (die {computer_die_value})")
