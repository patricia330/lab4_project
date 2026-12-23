START_ROOM = "hall"
HAS_KEY_INITIAL = False

# Lab 4: List of rooms
rooms = ["hall", "lab", "storage", "exit"]

# Lab 4: Dictionary of full descriptions
descriptions = {
    "hall": "You are in the main hall. It is dark and smells of chemicals. There is a door north to the lab, east to storage, and south to the exit.",
    "lab": "You are in the laboratory. There is a strange device on the table. The exit is to the south.",
    "storage": "You are in the storage room. There are shelves with flasks around. A key lies on the table. The exit is to the west.",
    "exit": "You are at the exit door. You need a key to open it."
}

# Short descriptions when short=True
short_descriptions = {
    "hall": "Main hall (north: lab, east: storage, south: exit).",
    "lab": "Laboratory (south: hall).",
    "storage": "Storage room (west: hall).",
    "exit": "Exit door (north: hall)."
}

# Lab 4: Dictionary of exits
exits = {
    "hall": {"north": "lab", "east": "storage", "south": "exit"},
    "lab": {"south": "hall"},
    "storage": {"west": "hall"},
    "exit": {"north": "hall"}
}

# Lab 4: Set of visited rooms
visited = set()


# --- Lab 4 required functions ---

def describe(room, short=False):
    """Returns room description from the dictionary."""
    if short:
        return short_descriptions.get(room, "Unknown room.")
    return descriptions.get(room, "Unknown room.")


def move(room, direction):
    """Returns next room using exits dictionary, or None if blocked."""
    return exits.get(room, {}).get(direction.lower())


def visited_labels(visited_set):
    """Returns a list of visited room names."""
    return [r for r in rooms if r in visited_set]


def long_rooms(room_list):
    """Returns rooms with names longer than 4 characters."""
    return [r for r in room_list if len(r) > 4]


# --- Lab 4 required list generators ---

def room_descriptions_list():
    """Generator: 'room: description' for every room."""
    return [f"{r}: {descriptions[r]}" for r in rooms]


def long_rooms_list():
    """Generator: rooms with name length > 4."""
    return [r for r in rooms if len(r) > 4]