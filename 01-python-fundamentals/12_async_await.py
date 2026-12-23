import asyncio

async def fetch_item(item_id: int) -> dict:
    await asyncio.sleep(0.2)  # Simulates I/O, not a real network request.
    return {"id": item_id, "title": f"Task {item_id}"}

async def main():
    results = await asyncio.gather(
        fetch_item(1),
        fetch_item(2),
        fetch_item(3),
    )
    print(results)

if __name__ == "__main__":
    asyncio.run(main())

# Use async for I/O-bound operations with async-compatible libraries.
# CPU-heavy work usually needs multiprocessing or a worker system.
