# 1️⃣ Using *args
def sum_all(*numbers):
    print("Sum:", sum(numbers))

sum_all(1, 2, 3)

# 2️⃣ Using **kwargs
def print_info(**info):
    for key, value in info.items():
        print(key, ":", value)

print_info(name="Bek", age=20)

# 3️⃣ args with loop
def show_args(*args):
    for arg in args:
        print(arg)

show_args("A", "B", "C")

# 4️⃣ kwargs with specific keys
def show_student(**data):
    print("Name:", data.get("name"))
    print("GPA:", data.get("gpa"))

show_student(name="Ali", gpa=3.5)

# 5️⃣ Combined args and kwargs
def example(a, b, *args, **kwargs):
    print("a:", a)
    print("b:", b)
    print("args:", args)
    print("kwargs:", kwargs)

example(1, 2, 3, 4, name="Bek")
