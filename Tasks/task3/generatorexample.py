def generator_function():
    yield 10
    yield 20
    yield 30

result = generator_function()

print(next(result))
print(next(result))
print(next(result))

#highest salary
salaries = [20000, 35000, 25000, 45000, 50000, 15000]

def salary_generator():
    for salary in salaries:
        if salary > 40000:
            yield salary

for salary in salary_generator():
    print(salary)

##student grade
students = [
    {"name": "Manoj", "marks": 85},
    {"name": "Rahul", "marks": 65},
    {"name": "Kiran", "marks": 92},
    {"name": "Arun", "marks": 45},
    {"name": "Vijay", "marks": 88}
]

def ranking_generator():
    for student in students:
        if student["marks"] > 80:
            if student["marks"] >= 90:
                grade = "A+"
            else:
                grade = "A"

            yield student["name"], student["marks"], grade

for name, marks, grade in ranking_generator():
    print(name, marks, grade)