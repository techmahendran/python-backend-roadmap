from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    id: int
    name: str
    email: Optional[str] = None

def find_user(user_id: int) -> User | None:
    if user_id == 1:
        return User(id=1, name="Asha", email="asha@example.com")
    return None

print(find_user(1))
