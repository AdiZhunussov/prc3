# 1️⃣ School name
class Student:
    school = "KBTU"

    def __init__(self, name):
        self.name = name

s1 = Student("Bek")
print(s1.name, s1.school)


# 2️⃣ Counter example
class Counter:
    count = 0

    def __init__(self):
        Counter.count += 1

c1 = Counter()
c2 = Counter()
print("Objects created:", Counter.count)


# 3️⃣ Shared value
class Company:
    company_name = "TechCorp"

emp1 = Company()
emp2 = Company()
print(emp1.company_name, emp2.company_name)


# 4️⃣ Modify class variable
class Example:
    value = 10

Example.value = 20
print(Example.value)


# 5️⃣ Access via instance
class Test:
    number = 100

obj = Test()
print(obj.number)
