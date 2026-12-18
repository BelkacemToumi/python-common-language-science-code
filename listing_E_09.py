# Listing E.9 (book code, exactly as printed)
# tests/test_beam.py
"""Unit tests for the Beam class."""
import unittest
from structcalc.beam import Beam
from structcalc.materials import Timber, Steel, Concrete, AVAILABLE_MATERIALS
 
 
class TestBeam(unittest.TestCase):
 
    def test_moment_of_inertia(self):
        b = Beam("B1", Timber(), width=0.2, height=0.4, span=4.0,
                 load=5000)
        self.assertAlmostEqual(b.moment_of_inertia(), 0.0010667, places=6)
 
    def test_beam_passes_simplified_checks(self):
        b = Beam("B1", Timber(), width=0.2, height=0.4, span=4.0,
                 load=5000)
        self.assertTrue(b.passes_simplified_checks())
 
    def test_beam_fails_simplified_checks(self):
        b = Beam("B2", Steel(), width=0.05, height=0.10, span=6.0,
                 load=12000)
        self.assertFalse(b.passes_simplified_checks())
 
    def test_plain_concrete_is_limited_by_tension(self):
        # Stress 2.5 MPa: far below 16.7 MPa in compression, but above
        # the allowable tension of plain concrete (1.2 MPa): the stress check fails.
        b = Beam("B3", Concrete(), width=0.3, height=0.5, span=5.0,
                 load=10000)
        self.assertFalse(b.check_stress())
 
    def test_hand_calculation(self):
        # b=0.2 m, h=0.4 m, L=4 m, w=5000 N/m, E=11 GPa, calculated by hand:
        # M = 5000 * 4**2 / 8 = 10 000 N.m ; W = 0.2 * 0.4**2 / 6
        # sigma = M / W = 1.875 MPa ; I = 0.2 * 0.4**3 / 12
        # delta = 5 * 5000 * 4**4 / (384 * 11e9 * I) = 1.4205 mm
        b = Beam("B1", Timber(), width=0.2, height=0.4, span=4.0,
                 load=5000)
        self.assertAlmostEqual(b.max_stress() / 1e6, 1.875, places=6)
        self.assertAlmostEqual(b.max_deflection() * 1000, 1.4205, places=3)
 
    def test_scaling_laws(self):
        base = Beam("B", Steel(), 0.1, 0.2, 3.0, 1000)
        twice_load = Beam("B", Steel(), 0.1, 0.2, 3.0, 2000)
        twice_span = Beam("B", Steel(), 0.1, 0.2, 6.0, 1000)
        twice_height = Beam("B", Steel(), 0.1, 0.4, 3.0, 1000)
        self.assertAlmostEqual(twice_load.max_deflection() /
                               base.max_deflection(), 2)       # w
        self.assertAlmostEqual(twice_span.max_deflection() /
                               base.max_deflection(), 16)      # L**4
        self.assertAlmostEqual(twice_span.max_stress() /
                               base.max_stress(), 4)           # L**2
        self.assertAlmostEqual(twice_height.max_stress() /
                               base.max_stress(), 1 / 4)       # 1 / h**2
        self.assertAlmostEqual(twice_height.max_deflection() /
                               base.max_deflection(), 1 / 8)   # 1 / h**3
 
    def test_invalid_values_are_rejected(self):
        good = dict(width=0.2, height=0.4, span=4.0, load=5000)
        for change in ({"width": 0}, {"height": -0.4}, {"span": 0},
                       {"load": -1}, {"width": float("nan")},
                       {"span": float("inf")}):
            with self.assertRaises(ValueError):
                Beam("B", Timber(), **{**good, **change})
 
    def test_wrong_types_are_rejected(self):
        with self.assertRaises(TypeError):
            Beam("B", Timber(), width="0.2", height=0.4, span=4.0,
                 load=5000)
        with self.assertRaises(TypeError):
            Beam("B", "timber", width=0.2, height=0.4, span=4.0,
                 load=5000)
 
    def test_serialisation(self):
        b1 = Beam("B1", Timber(), width=0.2, height=0.4, span=4.0,
                  load=5000)
        d = b1.to_dict()
        b2 = Beam.from_dict(d, AVAILABLE_MATERIALS)
        self.assertEqual(b1.name, b2.name)
        self.assertEqual(type(b1.material).__name__,
                         type(b2.material).__name__)
 
 
if __name__ == "__main__":
    unittest.main()
