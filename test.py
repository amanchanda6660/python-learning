import csv

with open("students.csv", "r") as file:
    students = [row for row in csv.DictReader(file)]

for student in students: 
    student["gpa"] = float(student["gpa"])

top_cs = [s for s in students if s["major"] == "Computer Science" and s["gpa"] >= 3.5]

average = sum(s["gpa"] for s in top_cs) / len(top_cs)


print("Top CS students:")

for s in top_cs:
    print(f"{s['name']} - {s['gpa']}")

print(f"\nAverage GPA: {average:.2f}")