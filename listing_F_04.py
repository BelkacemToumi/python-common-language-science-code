# Listing F.4 (book code, exactly as printed)
try:
    design_flexure(300e3, b=0.20, d=0.30)
except ValueError as error:
    print("ValueError:", error)
