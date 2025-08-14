import os
# Get all files in current directory
files = os.listdir()
print("Python files and their sizes:")
for file in files:
    if file.endswith(".py"):
        size = os.path.getsize(file)  # Size in bytes
        print(f"{file} - {size} bytes")
