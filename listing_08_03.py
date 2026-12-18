# Listing 8.3 (book code, exactly as printed)
for n in range(2, 20):
    is_prime = True
    for divisor in range(2, n):
        if n % divisor == 0:
            is_prime = False
            break
    if is_prime:
        print(n)
