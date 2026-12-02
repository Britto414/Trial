def collect_scores(batch_name):
    scores = []
    while True:
        text = input(f"Enter score for {batch_name} (or 'done'): ")
        if text.lower() == "done":
            break
        if not text.isdigit():
            print(f"'{text}' is not a valid integer.")
            continue
        if int(text) > 100:
            print(f"{text} is out of range. Enter a value between 0 and 100.")
            continue
        scores.append(int(text))
    print(f"Collected {len(scores)} scores for {batch_name}.")
    return scores


def classify_and_count(data):
    counts = {"high": 0, "medium": 0, "low": 0, "skipped": 0}
    for item in data:
        if not isinstance(item, (int, float)) or item < 0:
            counts["skipped"] += 1
            continue
        if item >= 80:
            counts["high"] += 1
        elif item >= 60:
            counts["medium"] += 1
        else:
            counts["low"] += 1
    return counts


print(classify_and_count([95, 72, 40, None, "abc", -5]))
print(collect_scores("Batch A"))
