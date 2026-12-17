def format_cell(square, player_pos, computer_pos):
    markers = ""
    if player_pos == square:
        markers += "P"
    if computer_pos == square:
        markers += "C"
    content = f"{square}{markers}"
    return f"[{content:>5}]"
print(format_cell(1, 0, 0))    
print(format_cell(100, 0, 0))  
