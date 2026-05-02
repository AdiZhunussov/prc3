# 1️⃣ Basic inheritance
class Animal:
    def speak(self):
        print("Animal sound")

class Dog(Animal):
    pass

Dog().speak()


# 2️⃣ Inherited method
class Parent:
    def show(self):
        print("Parent method")

class Child(Parent):
    pass

Child().show()


# 3️⃣ Custom method
class Vehicle:
    def move(self):
        print("Moving")

class Car(Vehicle):
    def honk(self):
        print("Beep!")

car = Car()
car.move()
car.honk()


# 4️⃣ Inherit attributes
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    pass

s = Student("Ali")
print(s.name)


# 5️⃣ Different child
class Cat(Animal):
    pass

Cat().speak()
