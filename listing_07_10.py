# Listing 7.10 (book code, exactly as printed)
n = 7
print(f"Multiplication table of {n}:")
for i in range(1, 11):
    print(f"{n} x {i:>2} = {n * i:>3}")
