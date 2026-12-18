# Listing 8.10 (book code, exactly as printed)
# BAD
flag = False
for x in data:
    if x == target:
        flag = True
        break
 
# GOOD
found = False
for x in data:
    if x == target:
        found = True
        break
if found:
    print("Present")
