from pathlib import Path

# Location of this file and its folder
CURRENT_FILE = Path(__file__)
CURRENT_DIR = CURRENT_FILE.parent

print("Current file:", CURRENT_FILE)
print("Current directory:", CURRENT_DIR)

# Join paths with the / operator
SAMPLE_DIR = CURRENT_DIR / "sample_data"
SAMPLE_FILE = SAMPLE_DIR / "hello.txt"
print("Sample file path: ", SAMPLE_FILE)

# Create the folder and file so the demo works anywhere
SAMPLE_DIR.mkdir(exist_ok=True)
SAMPLE_FILE.write_text("Hello from pathlib!")
(SAMPLE_DIR / "notes.txt").write_text("Second file")

# Check whether the file exists
print("File exists:", SAMPLE_FILE.exists())

# Read the file
if SAMPLE_FILE.exists():
    print("Contents:", SAMPLE_FILE.read_text())

# Find all .txt files in the folder (* -> means anything/any file)
for txt_file in SAMPLE_DIR.glob("*.txt"): 
    print("Found:", txt_file.name)