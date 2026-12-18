def create_board():
    board = []
    for row in range(10):
        start = (9 - row) * 10 + 1
        squares = list(range(start, start + 10))
        if row % 2 == 0:
            squares.reverse()
        board.append(squares)
    return board

board = create_board()

flat = []
for row in board:
    for square in row:
        flat.append(square)
print("Case 9 (flattened count):", len(flat))
print("Case 10 (unique count):", len(set(flat)))
