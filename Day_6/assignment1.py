# List Methods

scores = [85, 42, 91, 67, 78]

print("Original list:", scores)

# 1. append() - Add an item
scores.append(88)
print("After append:", scores)

# 2. insert() - Add at a specific position
scores.insert(0, 100)
print("After insert:", scores)

# 3. extend() - Add multiple items
scores.extend([72, 65])
print("After extend:", scores)

# 4. remove() - Remove a specific value
scores.remove(42)
print("After remove:", scores)

# 5. pop() - Remove the last item
scores.pop()
print("After pop:", scores)

# 6. pop(index) - Remove using index
scores.pop(0)
print("After pop(0):", scores)

# 7. index() - Find the position
print("Index of 91:", scores.index(91))

# 8. count() - Count occurrences
print("Count of 55:", scores.count(55))

# 9. copy() - Copy the list
copy_scores = scores.copy()
print("Copied list:", copy_scores)

# 10. clear() - Remove all items
copy_scores.clear()
print("After clear:", copy_scores)

# 11. sorted() - Create a new sorted list
names = ["Charlie", "Alice", "Bob"]

new_names = sorted(names)
print("Sorted new list:", new_names)

# 12. sort() - Sort the original list
names.sort()
print("Sorted original list:", names)

# 13. reverse() - Reverse the list
numbers = [1, 2, 3, 4, 5]

numbers.reverse()
print("Reversed list:", numbers)