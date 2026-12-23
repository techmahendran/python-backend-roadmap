# 04 — MongoDB

Install `pymongo`. Learn database/collection/document, BSON/ObjectId, CRUD,
indexes, unique constraints, aggregation pipeline, pagination, connection
pooling and Atlas network access.

For this repository, synchronous PyMongo is used in the small example. In an
async FastAPI application choose an async-compatible driver and use it
consistently; do not block the event loop with synchronous database calls.
