from functools import partial
from pathlib import Path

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


actions = []
for button in line.split():
    # Remove surrounding brackets
    button = button[1:-1]
    if button.isdigit():
        actions.append(partial(add_digit, digit=int(button)))
    elif button.startswith("*"):
        actions.append(partial(multiply_by_digit, digit=int(button[1])))
    elif button.startswith("/"):
        actions.append(partial(divide_by_digit, digit=int(button[1])))
    elif "->" in button:
        actions.append(
            partial(replace_digit, digit_1=int(button[0]), digit_2=int(button[3]))
        )
    elif button == "oct":
        actions.append(to_octal)
    elif button == "bksp":
        actions.append(backspace)


seen = {0}
frontier = {0}
while frontier:
    new_frontier = set()
    for number in frontier:
        for action in actions:
            other = action(number)
            if other > 9999:
                continue
            if other not in seen:
                seen.add(other)
                new_frontier.add(other)
    frontier = new_frontier

print(sum(seen))
