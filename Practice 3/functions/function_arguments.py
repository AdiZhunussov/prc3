# 1️⃣ One argument
def greet(name):
    print(f"Hello, {name}!")

greet("Bek")

# 2️⃣ Two arguments
def add(a, b):
    print("Sum:", a + b)

add(5, 3)

# 3️⃣ Default argument
def country(name="Kazakhstan"):
    print("Country:", name)

country()
country("USA")

# 4️⃣ Keyword arguments
def student(name, age):
    print(f"{name} is {age} years old")

student(age=20, name="Ali")

# 5️⃣ Multiple arguments
def multiply(a, b, c):
    print("Result:", a * b * c)

multiply(2, 3, 4)
