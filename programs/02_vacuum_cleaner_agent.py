# VACUUM CLEANER AGENT

# Initial state of the environment
# A = Room A
# B = Room B
# Dirty = 1
# Clean = 0

room = {
    "A": 1,
    "B": 1
}

# Initial position of vacuum cleaner
position = "A"

print("================================")
print("      VACUUM CLEANER AGENT")
print("================================")

print("\nInitial State:")
print("Room A:", "Dirty" if room["A"] == 1 else "Clean")
print("Room B:", "Dirty" if room["B"] == 1 else "Clean")
print("Vacuum position:", position)

# Agent keeps working until both rooms are clean
while room["A"] == 1 or room["B"] == 1:

    print("\nCurrent position:", position)

    # If current room is dirty
    if room[position] == 1:

        print("Room", position, "is Dirty")
        print("Action: SUCK")

        # Clean the room
        room[position] = 0

    # If current room is already clean
    else:

        print("Room", position, "is Clean")

        # Move to the other room
        if position == "A":
            position = "B"
            print("Action: MOVE RIGHT")

        else:
            position = "A"
            print("Action: MOVE LEFT")


# Final state
print("\n================================")
print("          FINAL STATE")
print("================================")

print("Room A:", "Dirty" if room["A"] == 1 else "Clean")
print("Room B:", "Dirty" if room["B"] == 1 else "Clean")
print("Vacuum position:", position)

print("\nAll rooms are clean!")
print("Vacuum Cleaner Agent has completed its task.")
