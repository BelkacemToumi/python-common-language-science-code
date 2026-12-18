# Listing 6.12 (book code, exactly as printed)
n = 1
while n <= 5:
    print(n)
    if n == 3:
        break
    n += 1
else:
    print("This message will never be displayed.")
