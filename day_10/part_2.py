import itertools
from heapq import heappop, heappush
from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input.txt"


def solve_region(block):
    grid = block.split("\n")
    height, width = len(grid), len(grid[0])
    separations = []
    for col in range(1, width - 1):
        if all(grid[row][col] == "#" for row in range(height)):
            separations.append(col)
    separations = [0] + separations + [width - 1]
    mazes = []
    robot_positions = []
    shelter_positions = []
    for start, end in itertools.pairwise(separations):
        maze = {
            (row, col): symbol
            for row, line in enumerate(grid)
            for col, symbol in enumerate(line[start : end + 1])
        }
        mazes.append(maze)
        for position, symbol in maze.items():
            if symbol == "@":
                robot_positions.append(position)
            elif symbol == "S":
                shelter_positions.append(position)

    frontier = []
    robot_positions = tuple(robot_positions)
    shelter_positions = tuple(shelter_positions)
    steps_so_far = {robot_positions: 0}
    heappush(frontier, (0, robot_positions))
    while frontier:
        _, current_positions = heappop(frontier)

        if current_positions == shelter_positions:
            break
        for drow, dcol in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            new_positions = []
            for i, (maze, current_position) in enumerate(zip(mazes, current_positions)):
                new_positions.append(
                    (current_position[0] + drow, current_position[1] + dcol)
                    if maze[current_position[0] + drow, current_position[1] + dcol]
                    != "#"
                    else current_position
                )
            new_positions = tuple(new_positions)
            new_steps = steps_so_far[current_positions] + 1
            if (
                new_positions not in steps_so_far
                or new_steps < steps_so_far[new_positions]
            ):
                steps_so_far[new_positions] = new_steps
                heuristic = max(
                    abs(robot[0] - shelter[0]) + abs(robot[1] - shelter[1])
                    for robot, shelter in zip(new_positions, shelter_positions)
                )
                priority = new_steps + heuristic
                heappush(frontier, (priority, new_positions))
    return steps_so_far[tuple(shelter_positions)]


total = 1
with open(INPUT_FILE) as f:
    for block in f.read().split("\n\n"):
        total *= solve_region(block)
print(total)
