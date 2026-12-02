def greet(name, greeting="Hello", *, punctuation="!"):
    return f"{greeting}, {name}{punctuation}"


def summarise(*values, label="Values", precision=2):
    if not values:
        raise ValueError("Give at least one value")
    average = sum(values) / len(values)
    low, high = min(values), max(values)
    return (
        f"{label}: count={len(values)}, avg={average:.{precision}f}, min={low:.{precision}f}, max={high:.{precision}f}"
    )


def build_record(name, **fields):
    return {"name": name, **fields}


def call_all(*funcs, value):
    return [func(value) for func in funcs]


print(greet("Alice"), greet("Bob", "Hi"), greet("Charlie", punctuation="."))
print(summarise(85, 92, 55, 78))
print(summarise(60, 70, label="Scores"))
print(build_record("Alice", score=92, city="Chennai", grade="A"))
print(call_all(str, float, bool, value=1))
