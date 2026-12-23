import sys
import os
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import game_map


@pytest.mark.parametrize("room,items,expected", [
    ("storage", [("storage", "key"), ("lab", "glass")], ["key"]),
    ("lab", [("storage", "key"), ("lab", "glass")], ["glass"]),
    ("hall", [("storage", "key"), ("lab", "glass")], []),
])
def test_room_items(room, items, expected):
    assert game_map.room_items(room, items) == expected


@pytest.mark.parametrize("room,inventory,expected", [
    ("storage", [], []),
    ("storage", ["key"], ["key"]),
    ("hall", ["key", "glass"], []),
    ("exit", ["key"], ["key"]),
])
def test_inventory_hints(room, inventory, expected):
    result = game_map.inventory_hints(room, inventory)
    assert result == expected
    assert "glass" not in result


@pytest.mark.parametrize("room,expected", [
    ("hall", ["north", "east", "south"]),
    ("lab", ["south"]),
    ("storage", ["west"]),
    ("exit", ["north"]),
])
def test_available_exits(room, expected):
    assert game_map.available_exits(room) == expected