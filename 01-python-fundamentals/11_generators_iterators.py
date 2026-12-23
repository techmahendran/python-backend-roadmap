def countdown(start: int):
    while start > 0:
        yield start
        start -= 1

for value in countdown(3):
    print(value)

# Generator expressions are lazy and useful for large sequences.
squares = (n * n for n in range(1_000_000))
print(next(squares))
