def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"

def calculate_total(*prices: float, tax: float = 0.0) -> float:
    return sum(prices) * (1 + tax)

def print_profile(**details) -> None:
    for key, value in details.items():
        print(f"{key}: {value}")

print(greet("Mahendran"))
print(calculate_total(100, 200, tax=0.18))
print_profile(role="Python Developer", experience=4)

# Avoid mutable defaults such as items=[].
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
