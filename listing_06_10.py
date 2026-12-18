# Listing 6.10 (book code, exactly as printed)
n = 0
while n < 10:
    n += 1
    if n % 2 == 0:      # if n is even
        continue        # skip the display
    print(n)
