# Listing E.2 (book code, exactly as printed)
# structcalc/beam.py
"""Calculation model of a simply supported beam under a uniform load."""
import math
from .materials import Material
 
 
class Beam:
    """
    Simply supported beam with a rectangular section,
    subjected to a uniformly distributed load.
    """
 
    def __init__(self, name, material, width, height, span, load):
        """
        Parameters:
            name (str): identifier of the beam.
            material (Material): material of the beam.
            width (float): width of the section, in m.
            height (float): height of the section, in m.
            span (float): span between the supports, in m.
            load (float): distributed load, in N/m.
        """
        if not isinstance(material, Material):
            raise TypeError("material must be a Material object.")
        self._check_positive("width", width)
        self._check_positive("height", height)
        self._check_positive("span", span)
        self._check_positive("load", load, strictly=False)
        self.name = name
        self.material = material
        self.width = width
        self.height = height
        self.span = span
        self.load = load
 
    @staticmethod
    def _check_positive(label, value, strictly=True):
        """Raises an error unless value is a finite, positive number."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{label} must be a number.")
        if not math.isfinite(value):
            raise ValueError(f"{label} must be finite.")
        if value < 0 or (strictly and value == 0):
            kind = "positive" if strictly else "zero or positive"
            raise ValueError(f"{label} must be {kind}.")
 
    def moment_of_inertia(self):
        """Moment of inertia of the section (m^4)."""
        return self.width * self.height ** 3 / 12
 
    def section_modulus(self):
        """Section modulus (m^3)."""
        return self.width * self.height ** 2 / 6
 
    def max_bending_moment(self):
        """Maximum bending moment, at the centre of the beam (N.m)."""
        return self.load * self.span ** 2 / 8
 
    def max_stress(self):
        """Maximum bending stress (Pa)."""
        return self.max_bending_moment() / self.section_modulus()
 
    def max_deflection(self):
        """Maximum deflection, at the centre of the beam (m)."""
        return (5 * self.load * self.span ** 4 /
                (384 * self.material.young_modulus * self.moment_of_inertia()))
 
    def allowable_deflection(self):
        """Allowable deflection, from the usual criterion span / 250 (m)."""
        return self.span / 250
 
    def check_stress(self):
        """True if the stress stays below the allowable limit."""
        return self.max_stress() <= self.material.allowable_tension
 
    def check_deflection(self):
        """True if the deflection stays below the allowable limit."""
        return self.max_deflection() <= self.allowable_deflection()
 
    def passes_simplified_checks(self):
        """True if both simplified checks pass (not a safety certificate)."""
        return self.check_stress() and self.check_deflection()
 
    def to_dict(self):
        """Converts the beam into a dictionary for JSON saving."""
        return {
            "name": self.name,
            "material": type(self.material).__name__,
            "width": self.width,
            "height": self.height,
            "span": self.span,
            "load": self.load,
        }
 
    @classmethod
    def from_dict(cls, data, available_materials):
        """Rebuilds a beam from a dictionary."""
        material = available_materials[data["material"]]()
        return cls(
            name=data["name"],
            material=material,
            width=data["width"],
            height=data["height"],
            span=data["span"],
            load=data["load"],
        )
 
    def __str__(self):
        status = ("passes the simplified checks"
                  if self.passes_simplified_checks()
                  else "does NOT pass the simplified checks")
        return (f"{self.name} [{self.material.name}] "
                f"{self.width:.2f}×{self.height:.2f} m, "
                f"L={self.span:.1f} m — {status}")
