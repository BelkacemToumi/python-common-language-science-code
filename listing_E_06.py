# Listing E.6 (book code, exactly as printed)
# structcalc/app.py
"""Main logic of the application."""
from .interface import (
    ask_text, ask_positive_float, ask_material, ask_integer
)
from .beam import Beam
from .storage import load_beams, save_beams
 
 
def add_beam(beams):
    """Asks for the characteristics and adds a new beam."""
    print("\n--- New beam ---")
    name = ask_text("Name of the beam: ")
    material = ask_material()
    width = ask_positive_float("Width of the section (m): ")
    height = ask_positive_float("Height of the section (m): ")
    span = ask_positive_float("Span between supports (m): ")
    load = ask_positive_float("Distributed load (N/m): ")
    beam = Beam(name, material, width, height, span, load)
    beams.append(beam)
    print(f"Beam added: {beam}")
 
 
def list_beams(beams):
    """Displays the summary list of the beams."""
    if not beams:
        print("\nNo beam recorded.")
        return
    print("\n--- Beams ---")
    for i, b in enumerate(beams, start=1):
        print(f"{i:>3}. {b}")
 
 
def show_details(beams):
    """Displays the full calculation report of a beam."""
    list_beams(beams)
    if not beams:
        return
    try:
        index = ask_integer("Number of the beam to detail: ") - 1
        b = beams[index]
    except IndexError:
        print("Invalid number.")
        return
    print(f"\n--- Report: {b.name} ---")
    print(f"Material: {b.material}")
    print(f"Section: {b.width:.2f} × {b.height:.2f} m")
    print(f"Span: {b.span:.2f} m")
    print(f"Distributed load: {b.load:.1f} N/m")
    print(f"Moment of inertia: {b.moment_of_inertia():.6f} m^4")
    print(f"Section modulus: {b.section_modulus():.6f} m^3")
    print(f"Bending moment: {b.max_bending_moment() / 1000:.2f} kN.m")
    print(f"Maximum stress: {b.max_stress() / 1e6:.3f} MPa "
          f"(allowable: {b.material.allowable_tension / 1e6:.3f} MPa)")
    print(f"Maximum deflection: {b.max_deflection() * 1000:.2f} mm "
          f"(allowable: {b.allowable_deflection() * 1000:.2f} mm)")
    print(f"Stress check: "
          f"{'OK' if b.check_stress() else 'EXCEEDED'}")
    print(f"Deflection check: "
          f"{'OK' if b.check_deflection() else 'EXCEEDED'}")
    print(f"Conclusion: "
              f"{'PASSES' if b.passes_simplified_checks() else 'DOES NOT PASS'}"
              " THE SIMPLIFIED CHECKS")
 
 
def delete_beam(beams):
    """Deletes a beam by number."""
    list_beams(beams)
    if not beams:
        return
    try:
        index = ask_integer("Number of the beam to delete: ") - 1
        b = beams.pop(index)
        print(f"Beam deleted: {b.name}")
    except IndexError:
        print("Invalid number.")
 
 
def show_menu():
    """Displays the main menu."""
    print("\n=== StructCalc ===")
    print("1. Add a beam")
    print("2. List the beams")
    print("3. Show the detailed report of a beam")
    print("4. Delete a beam")
    print("0. Quit")
 
 
def main_loop(beams, path):
    """Main loop of the application."""
    while True:
        show_menu()
        choice = input("Your choice: ").strip()
        if choice == "0":
            save_beams(beams, path)
            print("Goodbye!")
            break
        elif choice == "1":
            add_beam(beams)
            save_beams(beams, path)
        elif choice == "2":
            list_beams(beams)
        elif choice == "3":
            show_details(beams)
        elif choice == "4":
            delete_beam(beams)
            save_beams(beams, path)
        else:
            print("Invalid choice.")
 
 
def launch(path="beams.json"):
    """Entry point of the application."""
    beams = load_beams(path)
    print(f"{len(beams)} beam(s) loaded.")
    main_loop(beams, path)
