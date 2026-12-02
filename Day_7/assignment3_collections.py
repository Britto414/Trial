from collections import Counter, defaultdict

EVENTS = [
    ("Alice", "Python", "pass"),
    ("Bob", "Git", "fail"),
    ("Charlie", "Python", "pass"),
    ("Alice", "Git", "pass"),
    ("Bob", "Python", "fail"),
    ("Diana", "Python", "pass"),
    ("Charlie", "Git", "pass"),
    ("Diana", "Git", "fail"),
    ("Eve", "Python", "fail"),
    ("Eve", "Git", "fail"),
]


def trainee_modules(events):
    result = defaultdict(list)
    for name, module, outcome in events:
        result[name].append(module)
    return dict(result)


def pass_by_module(events):
    result = defaultdict(set)
    for name, module, outcome in events:
        if outcome == "pass":
            result[module].add(name)
    return dict(result)


def outcome_counts(events):
    result = defaultdict(Counter)
    for name, module, outcome in events:
        result[module][outcome] += 1
    return dict(result)


def top_modules(events, n=3):
    return Counter(module for name, module, outcome in events).most_common(n)


print(trainee_modules(EVENTS))
print(pass_by_module(EVENTS))
print(outcome_counts(EVENTS))
print(top_modules(EVENTS))
