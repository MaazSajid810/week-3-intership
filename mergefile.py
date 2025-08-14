# File names
file1 = "file1.txt"
file2 = "file2.txt"
merged_file = "merged.txt"
# Open merged file in write mode
with open(merged_file, "w", encoding="utf-8") as outfile:
    # Write content of first file
    with open(file1, "r", encoding="utf-8") as infile1:
        outfile.write(infile1.read())
        outfile.write("\n")  # Optional: add a newline
    # Write content of second file
    with open(file2, "r", encoding="utf-8") as infile2:
        outfile.write(infile2.read())

print("Files merged into 'merged.txt' successfully!")
