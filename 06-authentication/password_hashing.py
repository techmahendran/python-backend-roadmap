# Passlib bcrypt example for learning.
from passlib.context import CryptContext

password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return password_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_context.verify(plain_password, hashed_password)

if __name__ == "__main__":
    stored_hash = hash_password("change-this-demo-password")
    print("Hash:", stored_hash)
    print("Valid:", verify_password("change-this-demo-password", stored_hash))
