from collections import defaultdict
from functools import partial
from operator import add, sub
from pathlib import Path

from parse import parse

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input.txt"


def middle(left, right):
    return (left + right) / 2


def left(middle, right):
    return 2 * middle - right


def right(left, middle):
    return 2 * middle - left


# dict of names of known position with key = name, value = position
coordinates = {}
# dict of names: other names it depends on, equation
depends = defaultdict(dict)
with open(INPUT_FILE) as f:
    for line in f.read().splitlines():
        if result := parse("{} is at {:d},{:d}", line):
            obj, row, col = result
            coordinates[obj] = row + 1j * col
        if result := parse("{} is {:d},{:d} from {}", line):
            destination, drow, dcol, source = result
            offset = drow + 1j * dcol
            depends[source][(destination,)] = partial(sub, offset)
            depends[destination][(source,)] = partial(add, offset)
        if result := parse("{} is between {} and {}", line):
            m, l, r = result
            depends[m][l, r] = middle
            # depends[l][m, r] = left
            # depends[r][l, m] = right

for position in coordinates:
    if position in depends:
        del depends[position]


def solve():
    for name, equations in depends.items():
        for dependents, equation in equations.items():
            if all(dependent in coordinates for dependent in dependents):
                values = [coordinates[dependent] for dependent in dependents]
                coordinates[name] = equation(*values)
                del depends[name]
                return


while "SHOVEL" not in coordinates:
    solve()

found = coordinates["SHOVEL"]
print(f"{int(found.real)},{int(found.imag)}")
