# Assignment 2: Decorators

import time


# A simple decorator
def announce(function):
    def wrapper():
        print("Function is starting")
        function()
        print("Function is finished")

    return wrapper


def greet():
    print("Hello!")


# Apply the decorator
greet = announce(greet)
greet()


# We can also use @ to apply a decorator
@announce
def farewell():
    print("Goodbye!")


farewell()


# Decorator to calculate how long a function takes
def timer(function):
    def wrapper(a, b):
        start = time.time()

        result = function(a, b)

        end = time.time()
        print("Time taken:", round(end - start, 4), "seconds")

        return result

    return wrapper


@timer
def slow_add(a, b):
    time.sleep(0.2)
    return a + b


print("Result:", slow_add(2, 3))
