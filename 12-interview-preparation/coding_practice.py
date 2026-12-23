def second_largest(numbers: list[int]) -> int | None:
    unique = sorted(set(numbers), reverse=True)
    return unique[1] if len(unique) >= 2 else None

def character_frequency(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
    return counts

def remove_duplicates(items: list) -> list:
    return list(dict.fromkeys(items))

def is_palindrome(text: str) -> bool:
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]

if __name__ == "__main__":
    print(second_largest([10, 5, 10, 8]))
    print(character_frequency("banana"))
    print(remove_duplicates([1, 2, 1, 3]))
    print(is_palindrome("A man, a plan, a canal: Panama"))
