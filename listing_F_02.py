# Listing F.2 (book code, exactly as printed)
g, q, span = 15.0, 8.0, 5.0                 # kN/m, kN/m, m
pu = 1.35 * g + 1.5 * q                     # ultimate load, kN/m
mu_moment = pu * span ** 2 / 8              # ultimate moment, kN.m
print(f"pu = {pu:.2f} kN/m")
print(f"Mu = {mu_moment:.2f} kN.m")
 
result = design_flexure(mu_moment * 1e3, b=0.30, d=0.45)
print(f"mu     = {result['mu']:.3f}")
print(f"alpha  = {result['alpha']:.3f}")
print(f"z      = {result['z']:.3f} m")
print(f"As     = {result['As_required'] * 1e4:.2f} cm2")
print(f"As min = {result['As_min'] * 1e4:.2f} cm2")
for diameter, number in bars(result["As"]).items():
    print(f"  {number} bars of {diameter} mm")
