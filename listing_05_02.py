# Listing 5.2 (book code, exactly as printed)
mark = 14
 
if mark >= 16:
    grade = "Very good"
elif mark >= 14:
    grade = "Good"
elif mark >= 12:
    grade = "Fairly good"
elif mark >= 10:
    grade = "Pass"
else:
    grade = "Failed"
 
print(f"Grade: {grade}")
