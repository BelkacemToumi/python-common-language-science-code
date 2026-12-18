# Listing 8.2 (book code, exactly as printed)
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i * j:>2}", end=" ")
    print()      # new line after each row of the table
