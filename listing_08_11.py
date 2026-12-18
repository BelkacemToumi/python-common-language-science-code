# Listing 8.11 (book code, exactly as printed)
height = 5
for i in range(1, height + 1):
    spaces = " " * (height - i)
    stars = "*" * (2 * i - 1)
    print(spaces + stars)
