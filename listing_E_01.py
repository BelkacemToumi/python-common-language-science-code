# Listing E.1 (book code, exactly as printed)
# structcalc/materials.py
"""Construction materials available for the calculation of beams."""
 
 
class Material:
    """Represents a construction material (base class)."""
 
    def __init__(self, name, young_modulus, characteristic_strength,
                 safety_factor=1.5, tensile_strength=None):
        self.name = name
        self.young_modulus = young_modulus                  # E, in Pa
        self.characteristic_strength = characteristic_strength    # in Pa
        # allowable stress = characteristic strength / safety factor
        self.allowable_stress = characteristic_strength / safety_factor
        # In bending, the stretched face governs. For steel and timber the
        # limit is the same in tension and in compression; plain concrete
        # is much weaker in tension, so it gets its own, lower limit.
        if tensile_strength is None:
            tensile_strength = characteristic_strength
        self.allowable_tension = tensile_strength / safety_factor
 
    def __str__(self):
        return (f"{self.name} (E={self.young_modulus / 1e9:.0f} GPa, "
                f"σ_adm={self.allowable_stress / 1e6:.0f} MPa)")
 
 
class Concrete(Material):
    """Plain concrete C25/30 (simplified model, for teaching purposes)."""
 
    def __init__(self):
        # tensile_strength: 5 % fractile of the tensile strength of C25/30
        # (about 1.8 MPa, Eurocode 2 table 3.1: to be checked in the code)
        super().__init__("Concrete C25/30", young_modulus=31e9,
                         characteristic_strength=25e6,
                         tensile_strength=1.8e6)
 
 
class Steel(Material):
    """Common structural steel (S235)."""
 
    def __init__(self):
        super().__init__("Steel S235", young_modulus=210e9,
                         characteristic_strength=235e6)
 
 
class Timber(Material):
    """Common softwood timber, strength class C24."""
 
    def __init__(self):
        super().__init__("Timber C24", young_modulus=11e9,
                         characteristic_strength=24e6)
 
 
AVAILABLE_MATERIALS = {"Concrete": Concrete, "Steel": Steel, "Timber": Timber}
