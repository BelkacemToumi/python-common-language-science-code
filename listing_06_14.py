# Listing 6.14 (book code, exactly as printed)
import random
 
# The computer chooses a secret number between 1 and 100
secret = random.randint(1, 100)
attempts = 0
found = False
 
print("=== Guess the Number ===")
print("Guess the number between 1 and 100.")
 
while not found:
    guess = int(input("Your guess: "))
    attempts += 1
 
    if guess < secret:
        print("Higher!")
    elif guess > secret:
        print("Lower!")
    else:
        found = True
 
print(f"Well done! You found {secret} in {attempts} attempt(s).")
