# Using lambda with filter()

numbers = [1, 2, 3, 4, 5, 6]

# Filter even numbers
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print("Even numbers:", even_numbers)
numbers = [1, 2, 3, 4, 5, 6]

# 1️⃣ Even numbers
print(list(filter(lambda x: x % 2 == 0, numbers)))

# 2️⃣ Odd numbers
print(list(filter(lambda x: x % 2 != 0, numbers)))

# 3️⃣ Greater than 3
print(list(filter(lambda x: x > 3, numbers)))

# 4️⃣ Positive numbers
nums = [-2, -1, 0, 1, 2]
print(list(filter(lambda x: x > 0, nums)))

# 5️⃣ Divisible by 3
print(list(filter(lambda x: x % 3 == 0, numbers)))
