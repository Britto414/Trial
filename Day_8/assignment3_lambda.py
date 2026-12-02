STUDENTS = [
    {"name": "Alice", "grade": "A", "score": 92, "city": "Chennai"},
    {"name": "Bob", "grade": "C", "score": 55, "city": "Mumbai"},
    {"name": "Charlie", "grade": "B", "score": 78, "city": "Chennai"},
    {"name": "Diana", "grade": "A", "score": 88, "city": "Bangalore"},
    {"name": "Eve", "grade": "D", "score": 42, "city": "Mumbai"},
    {"name": "Frank", "grade": "B", "score": 85, "city": "Chennai"},
]

by_score = sorted(STUDENTS, key=lambda s: s["score"], reverse=True)
for s in by_score:
    print(s["name"], s["score"])

by_city = sorted(STUDENTS, key=lambda s: (s["city"], -s["score"]))
print([(s["city"], s["name"], s["score"]) for s in by_city])

best = max(STUDENTS, key=lambda s: s["score"])
worst = min(STUDENTS, key=lambda s: s["score"])
print(best["name"], worst["name"])

a_or_b = list(filter(lambda s: s["grade"] in ("A", "B"), STUDENTS))
print([s["name"] for s in a_or_b])

lines = list(map(lambda s: f"{s['name']}: {s['score']} ({s['grade']})", sorted(STUDENTS, key=lambda s: s["name"])))
print(lines)
