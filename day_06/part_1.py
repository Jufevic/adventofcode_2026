from collections import defaultdict
from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input.txt"

graph = defaultdict(set)

with open(INPUT_FILE) as f:
    for line in f.read().splitlines():
        start, connections = line.split("-")
        for connection in connections.split(","):
            graph[start].add(connection)
            graph[connection].add(start)

# Breadth-first search from the corners
queue = {light for light, connections in graph.items() if len(connections) == 2}
seen = queue.copy()
while queue:
    new_queue = set()
    for element in queue:
        for connection in graph[element]:
            if connection not in seen:
                new_queue.add(connection)
                seen.add(connection)
    if not new_queue:
        print(next(iter(queue)))
    queue = new_queue
