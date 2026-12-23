# Variables, primitive types, type conversion
name = "Mahendran"
age = 27
experience_years = 4
is_learning_python = True
salary = 8.5

print(name, age, experience_years, is_learning_python, salary)
print(type(name), type(age), type(salary))

age_as_text = str(age)
number = int("42")
price = float("19.99")
print(age_as_text, number, price)

# f-strings
print(f"{name} has {experience_years} years of experience.")

# Practice:
# 1. Store your city, role and target salary in variables.
# 2. Convert "2026" to an integer and add 1.
