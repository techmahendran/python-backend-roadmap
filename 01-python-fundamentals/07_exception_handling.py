def divide(a: float, b: float) -> float:
    try:
        return a / b
    except ZeroDivisionError as exc:
        raise ValueError("The denominator must not be zero") from exc

try:
    print(divide(10, 0))
except ValueError as error:
    print("Handled:", error)
finally:
    print("This always runs")

# Raise meaningful exceptions; do not hide errors with bare `except:`.
