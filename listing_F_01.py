# Listing F.1 (book code, exactly as printed)
# rc_beam.py
"""Steel section of a rectangular reinforced concrete beam in simple bending
(ultimate limit state, teaching calculator, method of CBA 93 / BAEL).
All the values must be checked in the current text of the code."""
 
from math import sqrt, pi, ceil
 
MU_LIMIT = {400: 0.392}      # limit reduced moment, steel Fe E 400
 
 
def design_flexure(mu_moment, b, d, fc28=25.0, fe=400.0):
    """Return a dictionary with the steel section As (m2).
 
    mu_moment: ultimate moment Mu (N.m)       b, d: width and depth (m)
    fc28, fe: strengths of concrete and steel (MPa)
    """
    fbu = 0.85 * fc28 / 1.5 * 1e6                 # Pa
    sigma_s = fe / 1.15 * 1e6                     # Pa
    mu = mu_moment / (b * d ** 2 * fbu)           # reduced moment
    if mu > MU_LIMIT[int(fe)]:
        raise ValueError(
            f"mu = {mu:.3f} > {MU_LIMIT[int(fe)]}: compression steel or "
            "a larger section is needed")
    alpha = 1.25 * (1 - sqrt(1 - 2 * mu))
    z = d * (1 - 0.4 * alpha)
    as_required = mu_moment / (z * sigma_s)
    ft28 = 0.6 + 0.06 * fc28
    as_min = 0.23 * b * d * ft28 / fe
    return {"mu": mu, "alpha": alpha, "z": z,
            "As": max(as_required, as_min), "As_required": as_required,
            "As_min": as_min}
 
 
def bars(section, diameters_mm=(14, 16, 20, 25)):
    """For each diameter, the number of bars (at least 2) giving the section."""
    options = {}
    for diameter in diameters_mm:
        area = pi * (diameter / 1000) ** 2 / 4
        options[diameter] = max(2, ceil(section / area - 1e-9))
    return options
