import json
students = [
    {"name": "Shahid", "age": 20, "city": "Bhopal", "course": "Python", "marks": 85},
    {"name": "Amit", "age": 22, "city": "Indore", "course": "Java", "marks": 65},
    {"name": "Raj", "age": 21, "city": "Bhopal", "course": "Python", "marks": 90},
    {"name": "Ravi", "age": 23, "city": "Indore", "course": "Java", "marks": 75}
]
with open('students.json', 'w') as file:
    json.dump(students, file, indent=4)
with open('students.json', 'r') as file:
    students_data = json.load(file)
for student in students_data:
    if student['marks'] > 70:
        print(student)
print("Total number of students:", len(students_data))
