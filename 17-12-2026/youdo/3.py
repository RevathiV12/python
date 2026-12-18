def get_square_label(square, player_pos, comp_pos):
    if square == player_pos and square == comp_pos:
        return str(square) + "PC"
    elif square == player_pos:
        return str(square) + "P"
    elif square == comp_pos:
        return str(square) + "C"
    else:
        return str(square)


print("Case 6:", get_square_label(4, 4, 4))
