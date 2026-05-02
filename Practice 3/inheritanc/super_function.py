# 1️⃣ Basic super
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

d = Dog("Buddy", "Labrador")
print(d.name, d.breed)


# 2️⃣ Call parent method
class Parent:
    def greet(self):
        print("Hello from parent")

class Child(Parent):
    def greet(self):
        super().greet()
        print("Hello from child")

Child().greet()


# 3️⃣ Math example
class A:
    def __init__(self, x):
        self.x = x

class B(A):
    def __init__(self, x, y):
        super().__init__(x)
        self.y = y

b = B(5, 10)
print(b.x, b.y)


# 4️⃣ String example
class Base:
    def message(self):
        print("Base message")

class Derived(Base):
    def message(self):
        super().message()
        print("Derived message")

Derived().message()


# 5️⃣ Animal example
class Bird(Animal):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color

bird = Bird("Parrot", "Green")
print(bird.name, bird.color)
