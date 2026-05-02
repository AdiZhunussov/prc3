# 1️⃣ Basic __init__
class Person:
    def __init__(self, name):
        self.name = name

p1 = Person("Bek")
print(p1.name)


# 2️⃣ Two parameters
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Ali", 20)
print(s1.name, s1.age)


# 3️⃣ Default value
class Country:
    def __init__(self, name="Kazakhstan"):
        self.name = name

c1 = Country()
print(c1.name)


# 4️⃣ Calculate inside __init__
class Rectangle:
    def __init__(self, width, height):
        self.area = width * height

r1 = Rectangle(5, 4)
print("Area:", r1.area)


# 5️⃣ Store list
class Group:
    def __init__(self, students):
        self.students = students

g1 = Group(["Bek", "Ali"])
print(g1.students)
