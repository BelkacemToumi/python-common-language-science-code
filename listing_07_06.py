# Listing 7.6 (book code, exactly as printed)
word = "programming"
vowels = "aeiouy"
counter = 0
for letter in word:
    if letter in vowels:
        counter += 1
print(f"The word contains {counter} vowels.")
