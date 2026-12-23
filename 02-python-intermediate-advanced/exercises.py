from contextlib import contextmanager
from concurrent.futures import ThreadPoolExecutor
import logging
import os
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Dictionary comprehension
squares = {n: n * n for n in range(1, 6)}
print(squares)

# Unpacking
first, *middle, last = [10, 20, 30, 40, 50]
print(first, middle, last)

# Closure
def multiplier(factor):
    def multiply(value):
        return value * factor
    return multiply

double = multiplier(2)
print(double(10))

# Context manager
@contextmanager
def managed_message(message):
    print("START:", message)
    try:
        yield
    finally:
        print("END:", message)

with managed_message("work"):
    print("Doing work")

# Thread pool is useful for blocking I/O-bound work.
def blocking_job(value):
    time.sleep(0.1)
    return value * 2

with ThreadPoolExecutor(max_workers=3) as executor:
    print(list(executor.map(blocking_job, [1, 2, 3])))

# Environment variables
environment = os.getenv("ENVIRONMENT", "development")
logger.info("Running in %s", environment)
