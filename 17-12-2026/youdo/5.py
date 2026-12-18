def next_turn(new_pos, current_turn):
    # Check if the current player won the game
    if new_pos == 100:
        return "no next turn"

    # Otherwise, switch turns between player and computer
    if current_turn == "player":
        return "computer next"
    else:
        return "player next"
print("Case 9:", next_turn(22, "player"))
print("Case 10:", next_turn(100, "player"))
