from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input_2.txt"

CONNECTIONS = {
    "|": (-1, 1),
    "-": (-1j, 1j),
    "F": (1, 1j),
    "7": (1, -1j),
    "L": (-1, 1j),
    "J": (-1, -1j),
}
REVERSED_CONNECTIONS = {
    frozenset(connections): symbol for symbol, connections in CONNECTIONS.items()
}
TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
grid = {}

with open(INPUT_FILE) as f:
    text = f.read().splitlines()

height = len(text)
width = len(text[0])

for row, line in enumerate(text):
    for col, element in enumerate(line):
        grid[row + 1j * col] = element

can_connect: dict[complex, tuple[set[complex], set[complex]]] = {}
for position, element in grid.items():
    # Only consider damaged traces
    if element != ".":
        continue
    required_connections = set()
    possible_connections = set()
    for d_position in (-1, 1j, 1, -1j):
        new_position = position + d_position
        # Ignore out of bound positions and obstructions
        if new_position not in grid:
            continue
        neighbour = grid[new_position]
        match neighbour:
            case "#":
                continue
            case ".":
                possible_connections.add(new_position)
            case "|" | "-" | "F" | "7" | "L" | "J":
                for connection in CONNECTIONS[neighbour]:
                    if position == new_position + connection:
                        required_connections.add(new_position)
                        break
    can_connect[position] = (required_connections, possible_connections)

has_simplifications = True
while has_simplifications:
    new_can_connect = can_connect.copy()
    has_simplifications = False
    for position, (required_connections, possible_connections) in can_connect.items():
        connections = (
            required_connections
            if len(required_connections) == 2
            else required_connections | possible_connections
        )
        if len(connections) > 2:
            continue
        deltas = {connection - position for connection in connections}
        symbol = REVERSED_CONNECTIONS[frozenset(deltas)]
        # We found a simplification
        grid[position] = symbol
        del new_can_connect[position]
        has_simplifications = True
        for d_pos in (-1, 1j, 1, -1j):
            new_position = position + d_pos
            if new_position in new_can_connect:
                # Remove impossible or required connections from "possible" connections
                new_can_connect[new_position][1].remove(position)
                # Mark required connections
                if d_pos in deltas:
                    new_can_connect[new_position][0].add(position)

    can_connect = new_can_connect

# Count print time
microseconds = 0
for position, element in grid.items():
    if element in TIMES:
        microseconds += TIMES[element] * (
            1 + int(position.real) + 1000 * int(position.imag)
        )
print(microseconds)
