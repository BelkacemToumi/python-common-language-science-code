# Listing 8.8 (book code, exactly as printed)
# BAD: useless work
for n in numbers:
    if n > 0:
        result = complex_calculation(n)
        print(result)
 
# GOOD: leave early
for n in numbers:
    if n <= 0:
        continue
    result = complex_calculation(n)
    print(result)
