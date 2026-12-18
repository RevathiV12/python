def get_board_row(row):
    start = (9 - row) * 10 + 1
    squares = list(range(start, start + 10))

    # Even row indexes (0, 2, 4, 6, 8) go right-to-left (descending)
    if row % 2 == 0:
        squares.reverse()

    return square
print("Case 5 (row 4):", get_board_row(4))
print("Case 6 (row 5):", get_board_row(5))
