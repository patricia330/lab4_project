import json
import random
import game_map
import storage

random.seed(42)

SAVE_FILE = "savegame.json"


def show_help():
    """Prints the list of available commands."""
    print("Available commands:")
    print("  help - list commands")
    print("  look - describe the current room")
    print("  go <direction> - move to another room")
    print("  take <item> - pick up an item")
    print("  items - show items in current room")
    print("  hints - show usable inventory items here")
    print("  exits - show available exits")
    print("  visited - show visited rooms")
    print("  save - save game to savegame.json")
    print("  load - load game from savegame.json")
    print("  exit - finish the game")


def describe_room(room, short=False):
    """Prints room description using game_map."""
    print(game_map.describe(room, short))


def move(room, direction):
    """Moves to another room if allowed, returns new room."""
    next_room = game_map.move(room, direction)
    if next_room is None:
        print("No such passage.")
        return room
    else:
        game_map.visited.add(next_room)
        print(f"You moved to {next_room}.")
        return next_room


def random_event():
    """Generates a random event: noise, find, light flicker."""
    event_num = random.randint(1, 6)
    if event_num == 1:
        print("A strange noise echoes from the dark corners...")
    elif event_num == 2:
        print("You notice something glinting on the floor, but it's just a piece of glass.")
    elif event_num == 3:
        print("The lights flicker for a moment.")


def main():
    print("Welcome to the laboratory! Find the key and exit through the door.")
    print("Type 'help' for a list of commands.")

    room = game_map.START_ROOM
    has_key = game_map.HAS_KEY_INITIAL
    inventory = []
    moves = 0

    game_map.visited.add(room)

    while True:
        raw_input = input("\n> ")
        command = raw_input.strip().lower()

        if command == "help":
            show_help()

        elif command == "look":
            describe_room(room)

        elif command == "items":
            print("Items here:", game_map.room_items(room))

        elif command == "hints":
            print("Usable inventory hints:", game_map.inventory_hints(room, inventory))

        elif command == "exits":
            print("Available exits:", game_map.available_exits(room))

        elif command == "visited":
            print("Visited rooms:", game_map.visited_labels(game_map.visited))

        elif command.startswith("go "):
            direction = command[3:].strip()
            old_room = room
            room = move(room, direction)
            if room != old_room:
                moves += 1
            random_event()

        elif command.startswith("take "):
            item = command[5:].strip()
            if room == "storage" and item == "key":
                if not has_key:
                    has_key = True
                    if "key" not in inventory:
                        inventory.append("key")
                    print("You took the key!")
                else:
                    print("You already took the key.")
            else:
                print("There is no such item here.")

        elif command == "save":
            state = {
                "room": room,
                "has_key": has_key,
                "inventory": inventory,
                "moves": moves,
            }
            storage.save_game(SAVE_FILE, state)
            print("Game saved.")

        elif command == "load":
            try:
                state = storage.load_game(SAVE_FILE)
                room = state["room"]
                has_key = state["has_key"]
                inventory = state["inventory"]
                moves = state["moves"]
                print("Game loaded.")
            except FileNotFoundError:
                print("Save file not found.")
            except (json.JSONDecodeError, KeyError, TypeError):
                print("Save file is corrupted or invalid.")

        elif command == "exit":
            if has_key:
                print("Congratulations! You used the key and escaped the laboratory!")
                break
            else:
                print("The door is locked. You need a key to exit.")

        else:
            print("Unknown command. Type 'help' for a list of commands.")


if __name__ == "_main_":
    main()