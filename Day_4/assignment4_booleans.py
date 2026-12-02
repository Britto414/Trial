"""Assignment 4: Booleans and None - Validation and Filtering."""


def is_empty_input(value: str | None) -> bool:
    return not value or not value.strip()


def get_display_name(name: str | None, default: str = "Anonymous") -> str:
    return (name or "").strip() or default


def count_passing(scores: list[int], threshold: int = 60) -> int:
    return sum(score >= threshold for score in scores)


def find_trainee(name: str, trainees: list[dict]) -> dict | None:
    for trainee in trainees:
        if trainee["name"].lower() == name.lower():
            return trainee
    return None


def describe_trainee(name: str, trainees: list[dict]) -> str:
    trainee = find_trainee(name, trainees)

    if trainee is None:
        return f"{name} not found in the batch"

    status = "PASS" if trainee["score"] >= 60 else "FAIL"
    return f"{trainee['name']}: {trainee['score']} ({status})"


print(is_empty_input(None))


print(get_display_name(None))


print(count_passing([85, 42, 91, 67, 78, 55, 96]))

trainees = [{"name": "Alice", "score": 92}, {"name": "Bob", "score": 55}]
print(find_trainee("alice", trainees))

print(describe_trainee("charlie", trainees))
