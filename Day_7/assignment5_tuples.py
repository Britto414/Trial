from collections import namedtuple

TraineeResult = namedtuple("TraineeResult", ["name", "score", "grade", "status"])


def parse_record(raw):
    parts = raw.split(":")
    if len(parts) != 2 or not parts[1].isdigit():
        raise ValueError("Format must be name:score, like Alice:92")
    return parts[0], int(parts[1])


def classify(name, score):
    if score >= 90:
        grade = "A"
    elif score >= 75:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "F"
    status = "PASS" if score >= 60 else "FAIL"
    return TraineeResult(name, score, grade, status)


def from_pairs(pairs):
    return [classify(name, score) for name, score in pairs]


print(parse_record("Alice:92"))
print(classify("Alice", 92))
print(from_pairs([("Alice", 92), ("Bob", 55)]))
