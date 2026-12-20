students = {
    "Ali": 88,
    "Sara":72,
    "Ahmed":99,
    "Zain":67
}

total_marks = 0

for marks in students.values():
    total_marks += marks

average = total_marks/len(students)

topper_name = None
highest_marks = 0

for name, marks in students.items():
    if marks > highest_marks:
        highest_marks = marks
        topper_name = name

print(average)
print(f"Topper is: {topper_name} and its marks is: {highest_marks}")
