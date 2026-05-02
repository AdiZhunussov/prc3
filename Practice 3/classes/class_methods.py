# 1️⃣ Calculator
class Calculator:
    def add(self, a, b):
        return a + b

calc = Calculator()
print(calc.add(2, 3))


# 2️⃣ Greeting method
class Greeter:
    def greet(self, name):
        print("Hello,", name)

g = Greeter()
g.greet("Dana")


# 3️⃣ Check even
class Number:
    def is_even(self, x):
        return x % 2 == 0

n = Number()
print(n.is_even(10))


# 4️⃣ String method
class Text:
    def upper_text(self, text):
        return text.upper()

t = Text()
print(t.upper_text("python"))


# 5️⃣ Power method
class Power:
    def square(self, x):
        return x ** 2

p = Power()
print(p.square(6))
