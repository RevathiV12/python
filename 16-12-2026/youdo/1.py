def get_board_row(row):
    start = (9 - row) * 10 + 1
    end = start + 10
    squares = list(range(start, end))
    if row % 2 == 0:
        squares.reverse()

    return squares
print("Case 1 (row 0):", get_board_row(0))

print("Case 2 (row 9):", get_board_row(9))
