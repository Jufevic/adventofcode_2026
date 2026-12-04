from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input_1.txt"


def min_instructions(line: str) -> int:
    """Return the minimum needed number of instructions to print a line."""
    line_length = len(line)
    for pattern_length in range(1, line_length):
        if all(
            len(set(line[start::pattern_length]) - {"?"}) <= 1
            for start in range(pattern_length)
        ):
            return pattern_length
    return line_length


with open(INPUT_FILE) as f:
    line = "".join(f.read().splitlines())
    print(min_instructions(line))
