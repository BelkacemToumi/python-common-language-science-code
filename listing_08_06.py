# Listing 8.6 (book code, exactly as printed)
# Cumulative total across all rows
total = 0
for i in range(3):
    for j in range(3):
        total += 1
    print(f"i={i}, cumulative total={total}")
