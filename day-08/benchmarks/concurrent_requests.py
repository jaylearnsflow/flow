import asyncio
import time
import httpx


async def make_request(client: httpx.AsyncClient) -> int:
    response = await client.get(
        "http://127.0.0.1:8000/health"
    )
    response.raise_for_status()
    return response.status_code


async def main():
    start_time = time.perf_counter()

    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(
            *[make_request(client) for _ in range(100)]
        )

    total_time = time.perf_counter() - start_time
    successful_requests = sum(1 for status in results if status == 200)

    print(f"Total execution time: {total_time:.4f} seconds")
    print(f"Successful requests: {successful_requests}/100")


if __name__ == "__main__":
    asyncio.run(main())