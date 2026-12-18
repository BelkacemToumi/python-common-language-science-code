# Listing 6.7 (book code, exactly as printed)
total = 0
value = int(input("Enter a number (0 to finish): "))
 
while value != 0:
    total += value
    value = int(input("Enter a number (0 to finish): "))
 
print(f"Sum: {total}")
