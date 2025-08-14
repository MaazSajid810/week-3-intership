import csv
import json
# Step 1: Create a CSV file
csv_file = "students.csv"
json_file = "students.json"
# Sample student data
students = [
    ["name", "roll_no", "grade"],  # Header row
    ["Ali", 1, "A"],
    ["Sara", 2, "B"],
    ["Hamza", 3, "A+"]
]
# Write CSV file
with open(csv_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(students)
print(f"CSV file '{csv_file}' created successfully!")
# Step 2: Read CSV and convert to JSON
data = []
with open(csv_file, "r", encoding="utf-8") as f:
    csv_reader = csv.DictReader(f)  # Reads CSV into dictionaries
    for row in csv_reader:
        data.append(row)
# Step 3: Save JSON file
with open(json_file, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)
print(f"CSV file '{csv_file}' converted to JSON file '{json_file}' successfully!")
