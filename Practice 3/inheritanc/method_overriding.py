# 1️⃣ Override speak
class Animal:
    def speak(self):
        print("Animal sound")

class Cat(Animal):
    def speak(self):
        print("Meow")

Cat().speak()


# 2️⃣ Override move
class Vehicle:
    def move(self):
        print("Vehicle moves")

class Bike(Vehicle):
    def move(self):
        print("Bike rides")

Bike().move()


# 3️⃣ Override greet
class Person:
    def greet(self):
        print("Hello")

class Student(Person):
    def greet(self):
        print("Hi, I'm a student")

Student().greet()


# 4️⃣ Override calculation
class Calculator:
    def calculate(self, a, b):
        return a + b

class AdvancedCalculator(Calculator):
    def calculate(self, a, b):
        return a * b

print(AdvancedCalculator().calculate(3, 4))


# 5️⃣ Override string
class Text:
    def show(self):
        print("Base text")

class BoldText(Text):
    def show(self):
        print("**Bold text**")

BoldText().show()
