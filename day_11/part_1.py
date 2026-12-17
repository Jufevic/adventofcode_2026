from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input.txt"

acc = 2026
with open(INPUT_FILE) as f:
    for line in f.read().splitlines():
        exec(line + " else acc" if "if" in line else line)
print(acc)
