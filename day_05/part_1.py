from functools import partial
from pathlib import Path

from parse import parse

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input.txt"

with open(INPUT_FILE) as f:
    line = f.readline()


def add_digit(current, digit):
    return 10 * current + digit


def multiply_by_digit(current, digit):
    return current * digit


def divide_by_digit(current, digit):
    return current // digit


def replace_digit(current, digit_1, digit_2):
    text = str(current)
    new_text = text.replace(str(digit_1), str(digit_2))
    return int(new_text)


def to_octal(current):
    return int(oct(current)[2:])


def backspace(current):
    return current // 10


actions = {}
for button in line.split():
    # Remove surrounding brackets
    button = button[1:-1]
    if (result := parse("{:d}", button)) is not None:
        actions[button] = partial(add_digit, digit=result[0])
    elif (result := parse("*{:d}", button)) is not None:
        actions[button] = partial(multiply_by_digit, digit=result[0])
    elif (result := parse("/{:d}", button)) is not None:
        actions[button] = partial(divide_by_digit, digit=result[0])
    elif (result := parse("{:d}->{:d}", button)) is not None:
        (digit_1, digit_2) = result
        actions[button] = partial(replace_digit, digit_1=digit_1, digit_2=digit_2)
    elif button == "oct":
        actions[button] = to_octal
    elif button == "bksp":
        actions[button] = backspace


seen = {0}
frontier = {0}
for presses in range(3):
    new_frontier = set()
    for number in frontier:
        for action in actions.values():
            other = action(number)
            if other not in seen:
                seen.add(other)
                new_frontier.add(other)
    frontier = new_frontier

print(sum(seen))
