trainees = [
    {"name": "Charlie", "score": 78, "city": "Mumbai"},
    {"name": "Alice", "score": 92, "city": "Chennai"},
    {"name": "Bob", "score": 55, "city": "Chennai"},
    {"name": "Diana", "score": 92, "city": "Bangalore"},
    {"name": "Eve", "score": 67, "city": "Mumbai"}
]

# 1. Sort by score (highest to lowest)

by_score = trainees.copy()

by_score.sort(key=lambda trainee: trainee["score"], reverse=True)

print("Sorted by score:")
print(by_score)


# 2. Sort by name (A to Z)

by_name = sorted(trainees, key=lambda trainee: trainee["name"])

print("\nSorted by name:")
print(by_name)


# 3. Sort by score, then by name

sorted_trainees = sorted(
    trainees,
    key=lambda trainee: (-trainee["score"], trainee["name"])
)

print("\nSorted by score and name:")
print(sorted_trainees)


# 4. Sort by city, then by score

city_sorted = sorted(
    trainees,
    key=lambda trainee: (trainee["city"], -trainee["score"])
)

print("\nSorted by city and score:")
print(city_sorted)


# 5. Create a leaderboard

leaderboard = []

rank = 1

for trainee in sorted_trainees:

    result = f"Rank {rank}: {trainee['name']} - {trainee['score']} ({trainee['city']})"

    leaderboard.append(result)

    rank = rank + 1

print("\nLeaderboard:")

for result in leaderboard:
    print(result)