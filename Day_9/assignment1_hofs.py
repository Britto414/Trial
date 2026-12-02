# Assignment 1: Higher Order Functions

students = [" alice :92", "BOB:55", "charlie:78 ", "diana:92", "eve:45"]


# Convert each student string into a name and score
def parse_student(student):
    name, score = student.split(":")
    name = name.strip().title()
    score = int(score)
    return name, score


# Check whether a student passed
def is_passing(student):
    return student[1] >= 60


# Use map() to convert the data and filter() to keep passing students
def get_passing_students(students):
    converted_students = map(parse_student, students)
    passing_students = filter(is_passing, converted_students)
    return list(passing_students)


# Sort students from highest score to lowest score
def show_leaderboard(students):
    return sorted(students, key=lambda student: student[1], reverse=True)


# Find the highest and lowest scoring students
def find_top_and_bottom(students):
    top_student = max(students, key=lambda student: student[1])
    bottom_student = min(students, key=lambda student: student[1])
    return top_student[0], bottom_student[0]


passing = get_passing_students(students)

print("Passing students:", passing)
print("Leaderboard:", show_leaderboard(passing))
print("Top and bottom:", find_top_and_bottom(passing))

# Calculate total marks
total = sum(student[1] for student in passing)
print("Total marks:", total)
