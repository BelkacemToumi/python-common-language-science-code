# Listing 6.15 (book code, exactly as printed)
a, b = 0.0, 2.0
tolerance = 1e-6
 
while (b - a) > tolerance:
    m = (a + b) / 2
    if m ** 2 - 2 < 0:
        a = m
    else:
        b = m
 
print(f"Approximate root: {(a + b) / 2:.6f}")
