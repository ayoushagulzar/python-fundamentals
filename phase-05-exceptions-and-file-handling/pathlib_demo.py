from pathlib import Path

# Get the location of this Python file
CURRENT_FILE = Path(__file__)

print("Current file:", CURRENT_FILE)

# Get the parent directory
CURRENT_DIR = CURRENT_FILE.parent

print("Current directory:", CURRENT_DIR)

# Build a path to data.txt
DATA_FILE = CURRENT_DIR / "data" / "data.txt"

print("Data file path:", DATA_FILE)

# Check whether the file exists
print("File exists:", DATA_FILE.exists())