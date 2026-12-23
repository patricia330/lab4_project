import json


def save_game(path, state):
    """Saves game state dictionary to a JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(state, f)


def load_game(path):
    """Loads game state dictionary from a JSON file.
    Raises FileNotFoundError or json.JSONDecodeError if something is wrong."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)