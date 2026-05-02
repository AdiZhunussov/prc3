numbers = [1, 2, 3, 4]

# 1️⃣ Double numbers
print(list(map(lambda x: x * 2, numbers)))

# 2️⃣ Square numbers
print(list(map(lambda x: x ** 2, numbers)))

# 3️⃣ Convert to string
print(list(map(lambda x: str(x), numbers)))

# 4️⃣ Add 10
print(list(map(lambda x: x + 10, numbers)))

# 5️⃣ Absolute values
nums = [-1, -2, 3]
print(list(map(lambda x: abs(x), nums)))
