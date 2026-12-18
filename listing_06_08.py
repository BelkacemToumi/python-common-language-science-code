# Listing 6.8 (book code, exactly as printed)
answer = ""
while answer not in ("yes", "no"):
    answer = input("Do you want to continue? (yes/no): ")
 
print(f"You answered: {answer}")
