# Listing F.6 (book code, exactly as printed)
for d in (0.35, 0.40, 0.45, 0.50):
    r = design_flexure(100e3, b=0.30, d=d)
    print(f"d = {d:.2f} m   As = {r['As'] * 1e4:.2f} cm2")
