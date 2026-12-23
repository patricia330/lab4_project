import random
import game_map

random.seed(42)


def show_help():
    """Prints the list of available commands."""
    print("Available commands:")
    print("  help - list commands")
    print("  look - describe the current room")
    print("  go <direction> - move to another room")
    print("  take <item> - pick up an item")
    print("  visited - show visited rooms")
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

    # Lab 4: record starting room in the visited set
    game_map.visited.add(room)

    while True:
        raw_input = input("\n> ")
        command = raw_input.strip().lower()

        if command == "help":
            show_help()

        elif command == "look":
            describe_room(room)

        elif command == "visited":
            print("Visited rooms:", game_map.visited_labels(game_map.visited))

        elif command.startswith("go "):
            direction = command[3:].strip()
            room = move(room, direction)
            random_event()

        elif command.startswith("take "):
            item = command[5:].strip()
            if room == "storage" and item == "key":
                if not has_key:
                    has_key = True
                    print("You took the key!")
                else:
                    print("You already took the key.")
            else:
                print("There is no such item here.")

        elif command == "exit":
            if has_key:
                print("Congratulations! You used the key and escaped the laboratory!")
                break
            else:
                print("The door is locked. You need a key to exit.")

        else:
            print("Unknown command. Type 'help' for a list of commands.")


if __name__ == "__main__":
    main()