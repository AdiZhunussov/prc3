students = [
    {"name": "Ali", "grade": 85},
    {"name": "Bek", "grade": 92},
    {"name": "Dana", "grade": 78}
]

# 1️⃣ Sort by grade
print(sorted(students, key=lambda x: x["grade"]))

# 2️⃣ Sort by name
print(sorted(students, key=lambda x: x["name"]))

# 3️⃣ Sort descending
print(sorted(students, key=lambda x: x["grade"], reverse=True))

# 4️⃣ Sort numbers
numbers = [5, 2, 8, 1]
print(sorted(numbers, key=lambda x: x))

# 5️⃣ Sort by length
words = ["apple", "kiwi", "banana"]
print(sorted(words, key=lambda x: len(x)))
