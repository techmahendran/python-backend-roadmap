# List: ordered and mutable
skills = ["Python", "FastAPI", "MongoDB"]
skills.append("Docker")
skills[0] = "Advanced Python"
print(skills)

# Tuple: ordered and immutable
coordinates = (12.9, 80.2)
print(coordinates[0])

# Set: unique values
unique_ids = {1, 2, 2, 3}
unique_ids.add(4)
print(unique_ids)

# Dictionary: key/value pairs
task = {"id": 1, "title": "Learn APIs", "completed": False}
task["completed"] = True
print(task.get("title"))
for key, value in task.items():
    print(key, value)

# List comprehension
squares = [n * n for n in range(1, 6)]
print(squares)
