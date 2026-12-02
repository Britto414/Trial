x = "global"


def outer():
    x = "enclosing"

    def inner():
        print(x)

    inner()
    print(x)


outer()
print(x)

total = 100


def add_param(total, n):
    return total + n


def add_global(n):
    global total
    total = total + n
    return total


def apply(func, values):
    return [func(v) for v in values]


def compose(f, g):
    def h(x):
        return f(g(x))

    return h


def build_pipeline(*funcs):
    def pipeline(x):
        for func in funcs:
            x = func(x)
        return x

    return pipeline


OPERATIONS = {"double": lambda n: n * 2, "square": lambda n: n * n, "negate": lambda n: -n, "abs": abs}


def run_operation(name, value):
    func = OPERATIONS.get(name)
    if func is None:
        return None
    return func(value)


print(add_param(100, 5), add_global(5))
print(apply(lambda n: n * 2, [1, 2, 3, 4]))
print(compose(lambda n: n + 1, lambda n: n * 2)(5))
print(build_pipeline(lambda n: n * 2, lambda n: n + 10, lambda n: n // 3)(5))
print(run_operation("double", 7), run_operation("square", 4), run_operation("unknown", 5))
