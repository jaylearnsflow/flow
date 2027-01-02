# Day 8 — APIs with FastAPI & Async Python

## Overview

Built an asynchronous REST API service using **FastAPI**, implementing request validation, dependency injection, background processing, streaming responses, and concurrent HTTP benchmarking.

This project focuses on understanding how modern AI engineering applications expose APIs and handle multiple requests efficiently.

## Technologies Used

- Python
- FastAPI
- Pydantic
- HTTPX
- asyncio
- uv

## Features Implemented

### 1. REST API Development
- Implemented GET and POST endpoints.
- Used path parameters and query parameters.
- Created health-check and API information endpoints.

### 2. Pydantic Validation
- Defined request and response models using `BaseModel`.
- Applied field constraints using `Field()`.
- Implemented automatic request validation.
- Explored HTTP 422 validation errors.

### 3. Dependency Injection
- Used FastAPI's `Depends()` mechanism.
- Implemented reusable dependency functions.
- Injected API configuration into endpoints.

### 4. Asynchronous Programming
- Learned `async` and `await`.
- Used `asyncio.sleep()` for non-blocking waits.
- Executed multiple coroutines concurrently using `asyncio.gather()`.

### 5. Background Tasks
- Implemented background task processing using `BackgroundTasks`.
- Explored how tasks execute after an API response is sent.

### 6. Streaming Responses
- Implemented an asynchronous generator using `yield`.
- Built a streaming endpoint using `StreamingResponse`.
- Simulated token-by-token response generation.

### 7. Concurrent API Benchmarking
- Used `httpx.AsyncClient` to send concurrent HTTP requests.
- Executed 100 requests using `asyncio.gather()`.
- Measured execution time using `time.perf_counter()`.

## Benchmark Results

Tested the `/health` endpoint with 100 concurrent HTTP requests.

| Metric | Result |
|---|---:|
| Total requests | 100 |
| Successful requests | 100 |
| Failed requests | 0 |
| Success rate | 100% |
| Total execution time | 0.7372 seconds |
| Approximate throughput | 135.6 requests/second |

*Note: Results are from a local development environment and are not representative of production performance.*

## Project Structure

```text
day-08/
├── README.md
├── pyproject.toml
├── uv.lock
├── src/
│   └── api_service/
│       ├── __init__.py
│       └── main.py
└── benchmarks/
    └── concurrent_requests.py
```

## Running the Project

### 1. Install dependencies

```bash
uv sync
```

### 2. Start the FastAPI server

```bash
uv run fastapi dev src/api_service/main.py
```

### 3. Explore API documentation

Open:

```text
http://127.0.0.1:8000/docs
```

### 4. Run the concurrent benchmark

Keep the API server running and execute:

```bash
uv run python benchmarks/concurrent_requests.py
```

## Key Learnings

- Understanding HTTP and REST API fundamentals.
- Building APIs with FastAPI.
- Validating data using Pydantic.
- Managing dependencies using `Depends()`.
- Understanding asynchronous execution and concurrency.
- Implementing background tasks.
- Streaming responses for AI applications.
- Benchmarking APIs with asynchronous HTTP clients.

## Progress

**Day 8 — Completed**

Continuing the journey towards becoming an AI Engineer by building practical backend and API development skills.