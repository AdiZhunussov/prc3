# 1️⃣ Basic multiple inheritance
class A:
    def method_a(self):
        print("Method A")

class B:
    def method_b(self):
        print("Method B")

class C(A, B):
    pass

c = C()
c.method_a()
c.method_b()


# 2️⃣ Skills example
class Father:
    def skill(self):
        print("Gardening")

class Mother:
    def talent(self):
        print("Painting")

class Child(Father, Mother):
    pass

child = Child()
child.skill()
child.talent()


# 3️⃣ Math mix
class Add:
    def add(self, a, b):
        return a + b

class Multiply:
    def multiply(self, a, b):
        return a * b

class Calculator(Add, Multiply):
    pass

calc = Calculator()
print(calc.add(2, 3))
print(calc.multiply(2, 3))


# 4️⃣ String mix
class Upper:
    def upper(self, text):
        return text.upper()

class Lower:
    def lower(self, text):
        return text.lower()

class TextProcessor(Upper, Lower):
    pass

tp = TextProcessor()
print(tp.upper("hello"))
print(tp.lower("HELLO"))


# 5️⃣ Info mix
class Name:
    def get_name(self):
        return "Bek"

class Age:
    def get_age(self):
        return 20

class Person(Name, Age):
    pass

p = Person()
print(p.get_name(), p.get_age())
