age = 22
has_id = True

if age >= 18 and has_id:
    print("Eligible")
elif age >= 18:
    print("ID required")
else:
    print("Not eligible")

# Comparison: == != > < >= <=
# Logical: and, or, not
# Membership: in, not in
skills = ["Python", "FastAPI", "MongoDB"]
print("FastAPI" in skills)

# Ternary expression
status = "adult" if age >= 18 else "minor"
print(status)
