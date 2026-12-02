def make_multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply


def make_validator(min_val, max_val, field="value"):
    def validate(number):
        if min_val <= number <= max_val:
            return "valid"
        return f"{field} must be between {min_val} and {max_val}"

    return validate


def make_accumulator(initial=0):
    total = initial

    def add(number):
        nonlocal total
        total = total + number
        return total

    return add


def make_logger(prefix, *, uppercase=False):
    def log(message):
        print(f"{prefix}: {message.upper() if uppercase else message}")

    return log


double = make_multiplier(2)
triple = make_multiplier(3)
print(double(5), triple(5), double(triple(4)))

validate_score = make_validator(0, 100, "score")
print(validate_score(85), "|", validate_score(105))

acc = make_accumulator()
print(acc(10), acc(5), acc(20))

info = make_logger("[INFO]")
error = make_logger("[ERROR]", uppercase=True)
info("server started")
error("connection lost")
