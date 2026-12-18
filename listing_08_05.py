# Listing 8.5 (book code, exactly as printed)
found = False
for i in range(5):
    for j in range(5):
        if i * j == 6:
            found = True
            break
    if found:
        break
print(f"Found: i={i}, j={j}")
