# 1️⃣ Simple class
class Person:
    name = "Unknown"

person1 = Person()
print(person1.name)


# 2️⃣ Class with two attributes
class Car:
    brand = "Toyota"
    year = 2022

car1 = Car()
print(car1.brand, car1.year)


# 3️⃣ Empty class
class Empty:
    pass

obj = Empty()
print(type(obj))


# 4️⃣ Class with method
class Dog:
    def bark(self):
        print("Woof!")

dog1 = Dog()
dog1.bark()


# 5️⃣ Class with attribute modification
class Book:
    title = "Python Basics"

book1 = Book()
book1.title = "Advanced Python"
print(book1.title)
