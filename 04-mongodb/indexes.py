from connection import database

# Example: index title for searches. Unique indexes reject duplicate values.
database["tasks"].create_index("title")
database["users"].create_index("email", unique=True)
print("Indexes created")
