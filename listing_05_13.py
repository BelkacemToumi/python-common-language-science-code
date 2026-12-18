# Listing 5.13 (book code, exactly as printed)
calculated_stress = 145e6                         # Pa
yield_strength = 235e6                            # Pa (S235 steel)
safety_factor = 1.5
allowable_stress = yield_strength / safety_factor    # about 156.7 MPa
 
if calculated_stress <= allowable_stress:
    ratio = calculated_stress / allowable_stress
    print(f"Safety check passed (utilisation ratio: {ratio:.1%})")
else:
    print("ALERT: stress exceeded!")
