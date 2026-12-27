"""async/await: run waiting tasks concurrently on a single thread."""
import asyncio
import time


# `async def` creates a coroutine function
async def make(item, seconds):
    print(f"start {item}")
    await asyncio.sleep(seconds)  # this pause here and let other tasks run
    print(f"done  {item}")
    return item


async def one_by_one():
    a = await make("tea", 2)
    b = await make("toast", 1)
    return [a, b]


async def together():
    # gather runs both concurrently and keeps the argument order
    return await asyncio.gather(make("tea", 2), make("toast", 1))


async def main():
    for func in (one_by_one, together):
        print(f"\n--- {func.__name__} ---")
        start = time.perf_counter()
        results = await func()
        print(results, f"{time.perf_counter() - start:.1f}s")


if __name__ == "__main__":
    asyncio.run(main())  # starts the event loop