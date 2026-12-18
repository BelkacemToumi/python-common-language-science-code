# Listing E.5 (book code, exactly as printed)
# structcalc/interface.py
"""Interactions with the user."""
from .materials import AVAILABLE_MATERIALS
 
 
def ask_text(message, required=True):
    """Asks the user for a text."""
    while True:
        answer = input(message).strip()
        if answer or not required:
            return answer
        print("This field is required.")
 
 
def ask_positive_float(message):
    """Asks for a strictly positive decimal number."""
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
            print("The value must be strictly positive.")
        except ValueError:
            print("That is not a valid number.")
 
 
def ask_material():
    """Asks the user to choose a material among the available ones."""
    names = list(AVAILABLE_MATERIALS.keys())
    while True:
        print("Available materials:", ", ".join(names))
        answer = input("Material: ").strip().capitalize()
        if answer in AVAILABLE_MATERIALS:
            return AVAILABLE_MATERIALS[answer]()
        print("Invalid material. Try again.")
 
 
def ask_integer(message, minimum=1):
    """Asks for an integer >= minimum."""
    while True:
        try:
            value = int(input(message))
            if value >= minimum:
                return value
            print(f"Please enter an integer ≥ {minimum}.")
        except ValueError:
            print("That is not a valid integer.")
