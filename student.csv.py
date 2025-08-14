import csv
# Data for students
students = [
    ["name", "roll_no", "grade"],  # Header row
    ["Ali", 1, "A"],
    ["Sara", 2, "B"],
    ["Hamza", 3, "A+"]
]
# Create and write to student.csv
with open("student.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(students)
print("student.csv file created successfully!")
