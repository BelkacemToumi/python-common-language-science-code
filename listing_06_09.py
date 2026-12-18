# Listing 6.9 (book code, exactly as printed)
while True:
    command = input("> ")
    if command == "quit":
        print("Goodbye!")
        break
    print(f"You typed: {command}")
