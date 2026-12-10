from pathlib import Path

CURRENT_FOLDER = Path(__file__).absolute().parent
INPUT_FILE = CURRENT_FOLDER / "input.txt"
DEMO_INPUT_FILE = CURRENT_FOLDER / "demo_input.txt"

with open(INPUT_FILE) as f:
    seed = f.readline().split(": ")[1][:-1]
    password_start = int(f.readline().split(": ")[1][:-1])
    password_length = int(f.readline().split(": ")[1])

password = seed + seed[0]
step = 2
while len(password) < password_start + password_length - 1:
    password = password + password[2 * step - 2 : step - 2 : -1]
    step += 1

print(password[password_start - 1 : password_start - 1 + password_length])
