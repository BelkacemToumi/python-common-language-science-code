# Listing F.5 (book code, exactly as printed)
r = design_flexure(60e3, b=0.25, d=0.40)
print(f"mu = {r['mu']:.3f}")
print(f"As = {r['As'] * 1e4:.2f} cm2")
