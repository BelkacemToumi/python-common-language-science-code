# Listing F.7 (book code, exactly as printed)
def self_weight(width, height, density=2500.0, g=9.81):
    """Self-weight per metre (N/m) of a rectangular beam."""
    return width * height * density * g
 
b, h, span = 0.30, 0.50, 5.0
live = 8000.0                                      # N/m
w_modulus = b * h ** 2 / 6
for label, load in (("without self-weight", live),
                    ("with self-weight", live + self_weight(b, h))):
    moment = load * span ** 2 / 8
    print(f"{label:<20} stress = {moment / w_modulus / 1e6:.2f} MPa")
