

import platform
import sys

import pip


def print_environment_info() -> None:
   
    print("Python:", platform.python_version())
    print("pip:", pip.__version__)


    if sys.prefix != sys.base_prefix:
        print("Environment: virtual environment active")
    else:
        print("Environment: no virtual environment found")


def demonstrate_labels() -> None:
    """Show that two names can point to the same list."""
    a = [1, 2, 3]
    b = a  # b is NOT a copy. It is a second name for the same list.

    print("id(a) == id(b):", id(a) == id(b))

    a[0] = 99 
    print("After modifying through 'a':")
    print("a =", a)
    print("b =", b, "  # b ALSO changed -- same object")


def append_to_batch(name: str, batch: list[str] = []) -> list[str]:

    return batch


def append_to_batch_fixed(name: str, batch: list[str] | None = None) -> list[str]:

    if batch is None:
        batch = []  # A fresh list for every call
    batch.append(name)
    return batch


print_environment_info()

print()
demonstrate_labels()

print()
print("Buggy version:")
print("Call 1:", append_to_batch("Alice"))
print("Call 2:", append_to_batch("Bob"), "  # Bug: Bob should be alone")

print()
print("Fixed version:")
print("Call 1:", append_to_batch_fixed("Alice"))
print("Call 2:", append_to_batch_fixed("Bob"), "  # Correct")
