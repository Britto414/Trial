import time
from contextlib import suppress

class Stopwatch:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, error_type, error, traceback):
        total = time.perf_counter() - self.start
        print("Time:", round(total, 2), "seconds")
        return False

with Stopwatch():
    time.sleep(1)

settings = {"theme": "dark"}
with suppress(KeyError):
    settings.pop("language")
print(settings)
