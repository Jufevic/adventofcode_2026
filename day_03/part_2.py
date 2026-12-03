from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input_16.txt"

with open(INPUT_FILE) as f:
    grid = f.read().splitlines()

height, width = len(grid), len(grid[0])
squares = 0
for row, line in enumerate(grid):
    for col, element in enumerate(line):
        if element != "#":
            continue
        for dx in range(1, width - col):
            for dy in range(height - row):
                if all(
                    (0 <= new_y < height)
                    and (0 <= new_x < width)
                    and (grid[new_y][new_x] == "#")
                    for (new_y, new_x) in (
                        (row + dy, col + dx),
                        (row + dx, col - dy),
                        (row + dx + dy, col + dx - dy),
                    )
                ):
                    squares += 1

print(squares)
