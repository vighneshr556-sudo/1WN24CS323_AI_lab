def clean_room(rooms, position)
    if rooms[position] == Dirty
        rooms[position] = Clean
        print(f"Room {position} is now Clean")
    else
        print(fRoom {position} is already Clean)


def move_to(position, destination)
    print(f"Moving from {position} to {destination}")
    return destination


def cleaning_routine(rooms, start_position)
    position = start_position

    print(f"Starting at Room {position}...")
    clean_room(rooms, position)

    for room in rooms
        if room != start_position
            position = move_to(position, room)
            clean_room(rooms, position)

    print("All rooms have been checked and cleaned if necessary")
    print("Final room states" rooms)


if __name__ == __main__
    print("--- Vacuum Cleaner Environment Setup ---")

    state_a = input("Enter state for Room A (CleanDirty)" ).strip().capitalize()
    state_b = input("Enter state for Room B (CleanDirty)" ).strip().capitalize()

    if state_a not in [Clean, Dirty]
        state_a = Dirty
    if state_b not in [Clean, Dirty]
        state_b = Dirty

    rooms = {A state_a, B state_b}

    position = input("Enter initial cleaner position (AB)" ).strip().upper()
    if position not in [A, B]
        position = A

    cleaning_routine(rooms, position)