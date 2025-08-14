# File names
file1 = "file1.txt"
file2 = "file2.txt"
merged_file = "merged.txt"

# Step 1: Merge the files
with open(merged_file, "w", encoding="utf-8") as outfile:
    with open(file1, "r", encoding="utf-8") as f1:
        outfile.write(f1.read())
        outfile.write("\n")  # optional newline
    with open(file2, "r", encoding="utf-8") as f2:
        outfile.write(f2.read())

print(f"Files merged into '{merged_file}' successfully!")

# Step 2: Count lines, words, and characters
with open(merged_file, "r", encoding="utf-8") as f:
    content = f.read()

line_count = content.count("\n") + 1  # count lines
word_count = len(content.split())     # count words
char_count = len(content)             # count characters

print(f"Lines: {line_count}")
print(f"Words: {word_count}")
print(f"Characters: {char_count}")
