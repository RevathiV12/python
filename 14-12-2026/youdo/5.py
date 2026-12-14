stock = {
    "marker": 8,
    "notebook": 12,
    "ruler": 5,
    "folder": 4
}
print(list(stock.keys()))
print(list(stock.values()))
stock.update({"marker": 10, "eraser": 6})
print(stock.get("stapler", 0))
removed_qty = stock.pop("ruler")
print(removed_qty)
del stock["folder"]
total_qty = 0
under_ten_count = 0
for item, qty in stock.items():
    print(item, qty)
    total_qty += qty
    if qty < 10:
        under_ten_count += 1
print(total_qty)
print(under_ten_count)
