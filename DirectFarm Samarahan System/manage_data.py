import json
import os

def save_data(filename, data):
    """Saves the current list to a physical JSON file."""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

def load_data(filename, default_data):
    """Loads data from file; if file doesn't exist, use the dummy data."""
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            return json.load(f)
    return default_data