jumps = {
    3: 22,   
    8: 30,   
    17: 7    
}

def move_player(position, roll):
    new_pos = position + roll
    if new_pos > 100:
        return position
    if new_pos in jumps:
        return jumps[new_pos]

    return new_pos
print("Case 3:", move_player(4, 2))
print("Case 4:", move_player(97, 4))
