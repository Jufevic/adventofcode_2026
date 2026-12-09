import math
from collections import defaultdict
from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input.txt"
FIXED_COORDINATES = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}

graph = defaultdict(set)

with open(INPUT_FILE) as f:
    for line in f.read().splitlines():
        start, connections = line.split("-")
        for connection in connections.split(","):
            graph[start].add(connection)
            graph[connection].add(start)

size = math.isqrt(len(graph))

# Start from any corner
side = {light for light, connections in graph.items() if len(connections) == 3}
corners = {light for light, connections in graph.items() if len(connections) == 2}
corner = next(iter(corners))
# First line
coordinates = {}  # dict with keys = position, values = light number
row, col = 0, 0
coordinates[row, col] = corner
seen = {corner}
neighbour = next(iter(graph[corner]))
while neighbour not in corners:
    seen.add(neighbour)
    col += 1
    coordinates[row, col] = neighbour
    for other in graph[neighbour]:
        if other in seen:
            continue
        if other in side | corners:
            new_neighbour = other
            break
    neighbour = new_neighbour
coordinates[row, col + 1] = neighbour
seen.add(neighbour)

# Other lines
for row in range(1, size):
    for col in range(size):
        light = next(
            neighbour
            for neighbour in graph[coordinates[row - 1, col]]
            if neighbour not in seen
        )
        seen.add(light)
        coordinates[row, col] = light

# dict with keys = light number, values = position
reverse_coordinates = {v: k for k, v in coordinates.items()}

# Offset for 1st fixed coordinate
offset_row = FIXED_COORDINATES["1"][0] - reverse_coordinates["1"][0]
offset_col = FIXED_COORDINATES["1"][1] - reverse_coordinates["1"][1]
for light, (row, col) in reverse_coordinates.items():
    reverse_coordinates[light] = row + offset_row, col + offset_col

if (FIXED_COORDINATES["2"][0] - FIXED_COORDINATES["1"][0]) != 0 and (
    FIXED_COORDINATES["3"][1] - FIXED_COORDINATES["1"][1]
) != 0:
    # Flip up-down with 2nd fixed coordinates
    if (FIXED_COORDINATES["2"][0] - FIXED_COORDINATES["1"][0]) * (
        reverse_coordinates["2"][0] - reverse_coordinates["1"][0]
    ) < 0:
        for light, (row, col) in reverse_coordinates.items():
            reverse_coordinates[light] = 2 * FIXED_COORDINATES["1"][0] - row, col

    # Flip left-right with 3rd fixed coordinates
    if (FIXED_COORDINATES["3"][1] - FIXED_COORDINATES["1"][1]) * (
        reverse_coordinates["3"][1] - reverse_coordinates["1"][1]
    ) < 0:
        for light, (row, col) in reverse_coordinates.items():
            reverse_coordinates[light] = row, 2 * FIXED_COORDINATES["1"][1] - col

else:
    # Flip left-right with 2nd fixed coordinates
    if (FIXED_COORDINATES["2"][1] - FIXED_COORDINATES["1"][1]) * (
        reverse_coordinates["2"][1] - reverse_coordinates["1"][1]
    ) < 0:
        for light, (row, col) in reverse_coordinates.items():
            reverse_coordinates[light] = row, 2 * FIXED_COORDINATES["1"][1] - col

    # Flip up-down with 3rd fixed coordinates
    if (FIXED_COORDINATES["3"][0] - FIXED_COORDINATES["1"][0]) * (
        reverse_coordinates["3"][0] - reverse_coordinates["1"][0]
    ) < 0:
        for light, (row, col) in reverse_coordinates.items():
            reverse_coordinates[light] = 2 * FIXED_COORDINATES["1"][0] - row, col

    # TODO: rotate by 90° if necessary

print(reverse_coordinates["2026"])
