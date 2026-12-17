def format_cell(square, player_pos, computer_pos):
    markers = ""
    if player_pos == square:
        markers += "P"
    if computer_pos == square:
        markers += "C"
    return f"[{f'{square}{markers}':>5}]"
print(format_cell(22, 22, 4))    
print(format_cell(100, 100, 0))  
