# Assignment 3: functools.wraps and decorators

from functools import wraps


# Decorator without wraps
def shout_broken(function):
    def wrapper(score):
        result = function(score)
        return result.upper()

    return wrapper


@shout_broken
def grade(score):
    """Convert a score into a grade."""
    if score >= 90:
        return "A"
    else:
        return "B"


print("Without wraps:", grade.__name__)
print("Without wraps:", grade.__doc__)


# Decorator with wraps
def shout_fixed(function):
    @wraps(function)
    def wrapper(score):
        result = function(score)
        return result.upper()

    return wrapper


@shout_fixed
def grade_with_wraps(score):
    """Convert a score into a grade."""
    if score >= 90:
        return "A"
    else:
        return "B"


print("With wraps:", grade_with_wraps.__name__)
print("With wraps:", grade_with_wraps.__doc__)


# Decorator that repeats a function
def repeat(times):
    def decorator(function):
        @wraps(function)
        def wrapper():
            for i in range(times):
                function()

        return wrapper

    return decorator


@repeat(3)
def ping():
    print("Ping!")


ping()


# Decorator that checks whether text is empty
def require_non_empty(function):
    @wraps(function)
    def wrapper(text):
        if text == "":
            print("Error: text cannot be empty")
        else:
            function(text)

    return wrapper


@require_non_empty
def show_label(text):
    print("Label:", text)


show_label("Hello")
show_label("")
