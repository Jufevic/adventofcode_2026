from math import isqrt
from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input.txt"

with open(INPUT_FILE) as f:
    seed = f.readline().split(": ")[1][:-1]
    password_start = 100_000_000_000_000 + int(f.readline().split(": ")[1][:-1])
    password_length = int(f.readline().split(": ")[1])

n_seed = len(seed)


# Trianglar root, see
# https://en.wikipedia.org/wiki/Triangular_number#Triangular_roots_and_tests_for_triangular_numbers
def previous_position(n):
    if n < n_seed:
        return n
    step = (isqrt(8 * (n - n_seed) + 1) + 1) // 2
    offset = ((step + 1) * step) // 2 + n_seed - n - 1
    return previous_position(step - 1 + offset)


print(
    "".join(
        seed[previous_position(password_start - 1 + i)] for i in range(password_length)
    )
)
