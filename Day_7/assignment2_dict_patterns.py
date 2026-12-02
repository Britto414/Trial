TRAINEES = {
    "T001": {"name": "Priya", "dept": "Python", "scores": {"week1": 88, "week2": 92, "week3": 78}},
    "T002": {"name": "Rohan", "dept": "Python", "scores": {"week1": 55, "week2": 62, "week3": 70}},
    "T003": {"name": "Sneha", "dept": ".NET", "scores": {"week1": 90, "week2": 87, "week3": 95}},
    "T004": {"name": "Aditya", "dept": ".NET", "scores": {"week1": 45, "week2": 50, "week3": 58}},
}


def get_trainee(trainee_id):
    trainee = TRAINEES.get(trainee_id)
    if trainee is None:
        raise ValueError(f"{trainee_id} not found")
    return trainee


def get_average(trainee_id):
    scores = get_trainee(trainee_id).get("scores", {})
    return round(sum(scores.values()) / len(scores), 1)


def top_week(trainee_id):
    scores = get_trainee(trainee_id).get("scores", {})
    return max(scores.items(), key=lambda item: item[1])


def add_score(trainee_id, week, score):
    get_trainee(trainee_id)["scores"][week] = score


def safe_nested_get(data, *keys, default=None):
    for key in keys:
        if not isinstance(data, dict) or key not in data:
            return default
        data = data[key]
    return data


def averages_dict():
    return {trainee_id: get_average(trainee_id) for trainee_id in TRAINEES}


def dept_filter(dept):
    return {tid: t["name"] for tid, t in TRAINEES.items() if t["dept"] == dept}


def score_lookup():
    return {t["name"]: t["scores"] for _, t in TRAINEES.items()}


def top_performers(threshold=75.0):
    return {tid: avg for tid, avg in averages_dict().items() if avg > threshold}


print(get_average("T001"), top_week("T001"))
print(
    safe_nested_get(TRAINEES, "T001", "scores", "week1"),
    safe_nested_get(TRAINEES, "T001", "scores", "week99", default=0),
)
print(averages_dict())
print(dept_filter(".NET"))
print(score_lookup())
print(top_performers(75.0))
add_score("T002", "week4", 80)
print(TRAINEES["T002"]["scores"])
