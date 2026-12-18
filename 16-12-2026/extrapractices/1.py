n = int(input())

added_count = 0
removed_count = 0
zero_count = 0

total_added = 0
total_removed = 0

for i in range(n):
    entry = int(input())
    if entry > 0:
        added_count += 1
        total_added += entry
    elif entry < 0:
        removed_count += 1
        total_removed += -entry
    else:
        zero_count += 1

zero_label = "zero" if zero_count == 1 else "zeros"
print(f"Counts: {added_count} added, {removed_count} removed, {zero_count} {zero_label}. Totals: {total_added} added, {total_removed} removed.")
