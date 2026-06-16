students = {
    "Shahid": 85,
    "Ravi": 72,
    "Raj": 55,
    "Shorya": 90
}
for student, marks in students.items():
    if marks >= 75:
        print(f"{student} has Distinction")
    elif marks >= 60:
        print(f"{student} Pass")
    else:
        print(f"{student} Fail")
