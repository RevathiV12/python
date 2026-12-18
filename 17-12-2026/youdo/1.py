# Snakes and ladders shown in the visible board section
jumps = {
    3: 22,   # Ladder: 3 -> 22
    8: 30,   # Ladder: 8 -> 30
    17: 7    # Snake: 17 -> 7
}

def move_player(position, roll):
    new_pos = position + roll
    if new_pos in jumps:
        new_pos = jumps[new_pos]
    return new_pos

# Test Case 1: position 0 and roll 3 -> Expected: 22
print("Case 1:", move_player(0, 3))


print("Case 2:", move_player(14, 3))
