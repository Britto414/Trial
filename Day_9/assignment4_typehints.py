# Assignment 4: Type Hints

students = [" alice :92", "BOB:55", "charlie:78 ", "diana:92", "eve:45"]


# The type hints show what type of value we expect
def average(scores: list[int]) -> float:
    return sum(scores) / len(scores)


def count_grades(grades: list[str]) -> dict[str, int]:
    counts = {}

    for grade in grades:
        if grade in counts:
            counts[grade] = counts[grade] + 1
        else:
            counts[grade] = 1

    return counts


def parse_student(student: str) -> tuple[str, int]:
    name, score = student.split(":")
    return name.strip().title(), int(score)


def show_message(message: str) -> None:
    print(message)


def get_students(rows: list[str]) -> list[tuple[str, int]]:
    result = []

    for row in rows:
        student = parse_student(row)
        result.append(student)

    return result


def get_summary(records: list[tuple[str, int]]) -> dict[str, float]:
    scores = []

    for name, score in records:
        scores.append(score)

    return {
        "count": len(scores),
        "average": round(average(scores), 1),
        "highest": max(scores)
    }


print("Average:", average([90, 80]))
print("Grade count:", count_grades(["A", "B", "A"]))
print("Parsed student:", parse_student("Bob:55"))

show_message("Hello!")

student_records = get_students(students)
print("Student records:", student_records)
print("Summary:", get_summary(student_records))
