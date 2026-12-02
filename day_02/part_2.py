from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input_4.txt"
DEMO_INPUT_FILE_1 = CURRENT_FOLDER / "demo_input_5.txt"
DEMO_INPUT_FILE_2 = CURRENT_FOLDER / "demo_input_6.txt"
DEMO_INPUT_FILE_3 = CURRENT_FOLDER / "demo_input_7.txt"

COLORS = "oygbvr"

with open(INPUT_FILE) as f:
    colors = [c for c in f.readline()]

current_index = 5
steps = 0
for color in sorted(colors, key=COLORS.index, reverse=True):
    new_index = COLORS.index(color)
    steps += (new_index - current_index - 1) % 6 + 1
    current_index = new_index

print(steps)
