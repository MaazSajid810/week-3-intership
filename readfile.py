import sys
# Check if filename is provided
if len(sys.argv) < 2:
    print("Usage: python script.py <filename>")
    sys.exit()
# Get filename from argv
filename = sys.argv[1]
try:
    # Open and read the file
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
        print(f"Contents of '{filename}':\n")
        print(content)
except FileNotFoundError:
    print(f"Error: File '{filename}' not found.")
