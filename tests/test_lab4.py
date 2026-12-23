import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import game_map


def test_describe():
    assert "main hall" in game_map.describe("hall")
    assert game_map.describe("unknown") == "Unknown room."


def test_move():
    assert game_map.move("hall", "north") == "lab"
    assert game_map.move("hall", "east") == "storage"
    assert game_map.move("hall", "west") is None


def test_visited():
    game_map.visited.clear()
    game_map.visited.add("hall")
    game_map.visited.add("storage")
    labels = game_map.visited_labels(game_map.visited)
    assert "hall" in labels
    assert "storage" in labels


def test_long_rooms():
    result = game_map.long_rooms(game_map.rooms)
    assert "storage" in result
    assert "hall" not in result