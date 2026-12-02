from collections import deque

class BatchQueue:
    def __init__(self):
        self.tasks = deque()

    def enqueue(self, task):
        self.tasks.append(task)

    def dequeue(self):
        return self.tasks.popleft()

    def peek(self):
        return self.tasks[0]

    def is_empty(self):
        return len(self.tasks) == 0


def rolling_average(scores, window):
    recent = deque(maxlen=window)
    averages = []

    for score in scores:
        recent.append(score)
        avg = sum(recent) / len(recent)
        averages.append(round(avg, 1))

    return averages


queue = BatchQueue()

for name in ["Batch A", "Batch B", "Batch C", "Batch D"]:
    queue.enqueue(name)

print("Next:", queue.peek())

while not queue.is_empty():
    print("Processing:", queue.dequeue())

scores = [80, 90, 70, 85, 95, 60, 75]
print("Averages:", rolling_average(scores, 3))