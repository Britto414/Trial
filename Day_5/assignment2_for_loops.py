def sprint_report(num, tasks, statuses):
    lines = []
    for i, (task, status) in enumerate(zip(tasks, statuses), start=1):
        lines.append(f"Sprint {num} · Task {i}: {task} -- [{status.upper()}]")
    return lines


def fibonacci(n):
    numbers = []
    a, b = 0, 1
    for _ in range(n):
        numbers.append(a)
        a, b = b, a + b
    return numbers


def build_leaderboard(names, scores):
    medals = ["🥇", "🥈", "🥉"]
    lines = []
    for rank, (score, name) in enumerate(
        sorted(zip(scores, names), reverse=True), start=1
    ):
        medal = medals[rank - 1] if rank <= 3 else "    "
        lines.append(f"{medal} Rank {rank}: {name} -- {score} pts")
    return lines


print(sprint_report(1, ["Git setup", "Venv config"], ["done", "done"]))
print(fibonacci(8))
print(build_leaderboard(["Alice", "Bob", "Charlie", "Diana"], [78, 92, 85, 61]))
