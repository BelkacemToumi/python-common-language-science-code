# Listing 5.11 (book code, exactly as printed)
def is_even(x):
    return x % 2 == 0
 
x = -3
if x > 0 and is_even(x):
    print("x is a positive even number")
