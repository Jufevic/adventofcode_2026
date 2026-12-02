from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input.txt"
DEMO_INPUT_FILE_1 = CURRENT_FOLDER / "demo_input_1.txt"
DEMO_INPUT_FILE_2 = CURRENT_FOLDER / "demo_input_2.txt"
DEMO_INPUT_FILE_3 = CURRENT_FOLDER / "demo_input_3.txt"

COLORS = "roygbv"

current_index = 0
steps = 0
with open(INPUT_FILE) as f:
    for color in f.readline():
        new_index = COLORS.index(color)
        steps += (new_index - current_index - 1) % 6 + 1
        current_index = new_index

print(steps)
