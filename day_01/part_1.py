from collections import Counter
from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input.txt"

data = []
with open(INPUT_FILE) as f:
    for line in f.read().splitlines():
        data.append(int(line))

top_3 = Counter(data).most_common(3)
print(top_3[0][0] * top_3[1][0] * top_3[2][0])
