# Listing 6.13 (book code, exactly as printed)
n = 2
while n < 100:
    if 100 % n == 0:
        print(f"100 is divisible by {n}")
        break
    n += 1
else:
    print("100 is prime.")
