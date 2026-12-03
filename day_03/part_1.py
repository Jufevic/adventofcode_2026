from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input_9.txt"

with open(INPUT_FILE) as f:
    grid = f.read().splitlines()

height, width = len(grid), len(grid[0])
squares = 0
for row, line in enumerate(grid):
    for col, element in enumerate(line):
        if element != "#":
            continue
        for side in range(1, min((height - row - 1), (width - col - 1)) + 1):
            if (
                line[col + side] == "#"
                and grid[row + side][col] == "#"
                and grid[row + side][col + side] == "#"
            ):
                squares += 1

print(squares)
