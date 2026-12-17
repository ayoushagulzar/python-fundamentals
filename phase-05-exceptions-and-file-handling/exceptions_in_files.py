# "x" = create mode
# Creates a new file.
# Raises FileExistsError if the file already exists.

from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"

# WRITING
try:
    with open(DATA_DIR / "new_file.txt", "x") as file:
        file.write("New file created!")

except FileExistsError:
    print("File already exists!")

# READING
try:
     with open(DATA_DIR / "data.txt", "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
     print("Error: The file does not exist.")