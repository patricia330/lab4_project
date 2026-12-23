import sys
import os
import json
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import storage


@pytest.fixture
def save_file(tmp_path):
    return tmp_path / "savegame.json"


@pytest.mark.parametrize("state", [
    {"room": "hall", "has_key": False, "inventory": [], "moves": 0},
    {"room": "storage", "has_key": True, "inventory": ["key"], "moves": 3},
])
def test_save_load_roundtrip(save_file, state):
    storage.save_game(str(save_file), state)
    loaded = storage.load_game(str(save_file))
    assert loaded == state


def test_load_missing_file(tmp_path):
    missing = tmp_path / "does_not_exist.json"
    with pytest.raises(FileNotFoundError):
        storage.load_game(str(missing))


def test_load_invalid_json(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text("{not valid json", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        storage.load_game(str(bad))