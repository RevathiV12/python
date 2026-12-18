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

# Case 7: outer length -> Expected: 10
print("Case 7 (outer length):", len(board))

# Case 8: inner lengths -> Expected: all 10
inner_lengths = [len(row) for row in board]
print("Case 8 (inner lengths):", inner_lengths)
