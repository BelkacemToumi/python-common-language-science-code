# Listing E.4 (book code, exactly as printed)
# structcalc/storage.py
"""Loading and saving the beams in JSON format."""
import json
import os
from .beam import Beam
from .materials import AVAILABLE_MATERIALS
 
DEFAULT_FILE = "beams.json"
 
 
def load_beams(path=DEFAULT_FILE):
    """
    Loads the beams from a JSON file.
    Returns a list of Beam objects (empty if the file does not exist).
    """
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        print(f"Error while loading: {e}")
        return []
        if not isinstance(data, list):
            print("Error while loading: the file must contain a list.")
            return []
    beams = []
    for d in data:
        try:
            beams.append(Beam.from_dict(d, AVAILABLE_MATERIALS))
        except (KeyError, TypeError, ValueError) as e:
            print(f"Beam ignored (invalid data): {e}")
    return beams
 
 
def save_beams(beams, path=DEFAULT_FILE):
    """Saves the beams in a JSON file."""
    data = [b.to_dict() for b in beams]
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except OSError as e:
        print(f"Error while saving: {e}")
