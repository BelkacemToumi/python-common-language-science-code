# Listing F.3 (book code, exactly as printed)
b, h = 0.30, 0.50
w_modulus = b * h ** 2 / 6                   # section modulus, m3
tension_limit = 1.2e6                        # Pa, allowable tension of plain concrete
moment_plain = tension_limit * w_modulus / 1e3
print(f"moment carried by plain concrete: {moment_plain:.1f} kN.m")
print(f"moment to carry:                  {mu_moment:.1f} kN.m")
print(f"ratio: {moment_plain / mu_moment * 100:.0f} %")
