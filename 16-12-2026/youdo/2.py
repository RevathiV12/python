def get_square_at(row, col):
    start = (9 - row) * 10 + 1
    squares = list(range(start, start + 10))
    if row % 2 == 0:
        squares.reverse()

    return squares[col]
print("Case 3 (row 1, col 0):", get_square_at(1, 0))

print("Case 4 (row 8, col 9):", get_square_at(8, 9))
