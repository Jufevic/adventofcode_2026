import itertools
from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input.txt"


def solve_maze(maze):
    start = None
    goal = None
    for row, line in enumerate(maze):
        for col, symbol in enumerate(line):
            if symbol == "@":
                start = row, col
            elif symbol == "S":
                goal = row, col
    if start is None or goal is None:
        return 0
    seen = {start}
    queue = {start}
    steps = 0
    found = False
    while not found:
        new_queue = set()
        for row, col in queue:
            for drow, dcol in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                nrow, ncol = row + drow, col + dcol
                if (nrow, ncol) == goal:
                    found = True
                    break
                if maze[nrow][ncol] == "." and (nrow, ncol not in seen):
                    seen.add((nrow, ncol))
                    new_queue.add((nrow, ncol))
        queue = new_queue
        steps += 1

    return steps


def solve_region(block):
    grid = block.split("\n")
    height, width = len(grid), len(grid[0])
    separations = []
    for col in range(1, width - 1):
        if all(grid[row][col] == "#" for row in range(height)):
            separations.append(col)
    separations = [0] + separations + [width - 1]
    total = 0
    for start, end in itertools.pairwise(separations):
        maze = [grid[row][start : end + 1] for row in range(height)]
        total += solve_maze(maze)
    return total


total = 1
with open(INPUT_FILE) as f:
    for block in f.read().split("\n\n"):
        total *= solve_region(block)
print(total)
