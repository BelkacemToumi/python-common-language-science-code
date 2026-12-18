# Listing 7.12 (book code, exactly as printed)
strengths = [32.1, 33.4, 31.8, 34.0, 32.9]   # MPa
total = 0
for s in strengths:
    total += s
average = total / len(strengths)
print(f"Average strength: {average:.2f} MPa")
