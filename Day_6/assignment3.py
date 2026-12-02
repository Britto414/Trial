import copy

# 1. Shallow copy and deep copy

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

b = matrix
c = matrix.copy()
d = copy.deepcopy(matrix)

matrix[0][0] = 99

print("Original:", matrix)
print("B:", b)
print("C:", c)
print("D:", d)


# 2. Safe process - Sort each row without changing original data

def safe_process(records):

    new_records = copy.deepcopy(records)

    for row in new_records:
        row.sort()

    return new_records


result = safe_process([[3, 1, 2], [9, 7, 8]])

print("Sorted records:", result)


# 3. Ranked pairs - Combine names and scores

def ranked_pairs(names, scores):

    if len(names) != len(scores):
        raise ValueError("Lists must have the same length")

    result = []

    for i in range(len(names)):

        name = names[i]
        score = scores[i]

        result.append(f"{i + 1}. {name}: {score}")

    return result


print(ranked_pairs(
    ["Alice", "Bob", "Charlie"],
    [92, 55, 78]
))


# 4. Check batch - Check student scores

def check_batch(scores):

    any_distinction = False
    all_pass = True
    all_above_40 = True

    for score in scores:

        if score >= 90:
            any_distinction = True

        if score < 60:
            all_pass = False

        if score <= 40:
            all_above_40 = False

    result = {
        "any_distinction": any_distinction,
        "all_pass": all_pass,
        "all_above_40": all_above_40
    }

    return result


print(check_batch([85, 92, 67, 78, 96, 55]))


# 5. Flatten - Convert a nested list into a single list

def flatten(matrix):

    result = []

    for row in matrix:

        for number in row:
            result.append(number)

    return result


print(flatten([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]))