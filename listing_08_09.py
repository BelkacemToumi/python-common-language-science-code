# Listing 8.9 (book code, exactly as printed)
# BAD: too deep
for line in lines:
    if line:
        for word in line.split():
            if len(word) > 3:
                print(word.upper())
 
# GOOD: extraction into a function
def print_long_words(line):
    for word in line.split():
        if len(word) > 3:
            print(word.upper())
 
for line in lines:
    if line:
        print_long_words(line)
