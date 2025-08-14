import json
# File name for storing data
filename = "students.json"
# Step 1: Create student records
students = [
    {"name": "Ali", "roll_no": 1, "grade": "A"},
    {"name": "Sara", "roll_no": 2, "grade": "B"},
    {"name": "Hamza", "roll_no": 3, "grade": "A+"}
]
# Step 2: Save to JSON file
with open(filename, "w", encoding="utf-8") as file:
    json.dump(students, file, indent=4)
print("Student records saved to", filename)
# Step 3: Load JSON data from file
with open(filename, "r", encoding="utf-8") as file:
    loaded_students = json.load(file)
# Step 4: Print loaded data
print("\nLoaded Student Records:")
for student in loaded_students:
    print(f"Name: {student['name']}, Roll No: {student['roll_no']}, Grade: {student['grade']}")
