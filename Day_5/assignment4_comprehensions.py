trainees = [
    {"name": " priya ", "score": 88, "enrolled": True, "city": "Chennai"},
    {"name": "RAHUL", "score": 54, "enrolled": True, "city": "Bangalore"},
    {"name": " Sneha", "score": 91, "enrolled": False, "city": "Chennai"},
    {"name": "arjun", "score": 73, "enrolled": True, "city": "Mumbai"},
    {"name": " MEERA ", "score": 47, "enrolled": True, "city": "Chennai"},
]
print([t["name"].strip().title() for t in trainees])
print([t["score"] for t in trainees if t["enrolled"]])
print(
    {
        t["name"].strip().title(): t["score"]
        for t in trainees
        if t["enrolled"] and t["score"] >= 60
    }
)
print({t["city"] for t in trainees if t["enrolled"]})
print(
    [
        (t["name"].strip().title(), "PASS" if t["score"] >= 60 else "FAIL")
        for t in trainees
        if t["enrolled"]
    ]
)

total = sum(t["score"] for t in trainees if t["enrolled"])
count = sum(1 for t in trainees if t["enrolled"])
print(total, count, total / count if count else 0.0)
print(all(len(t["name"].strip()) > 3 for t in trainees if t["enrolled"]))
print(any(t["score"] >= 90 for t in trainees if t["enrolled"]))
