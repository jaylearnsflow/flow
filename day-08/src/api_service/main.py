
from fastapi import FastAPI

app = FastAPI(
    title="AI Engineering API",
    description="My Day 8 FastAPI learning project",
    version="1.0.0"
)


@app.get("/")
async def home():
    return {
        "message": "Welcome to my AI Engineering API!"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }


@app.get("/models")
async def get_models():
    return {
        "models": [
            "sentiment-analysis",
            "text-classification",
            "embedding-model"
        ]
    }

@app.get("/models/{model_id}")
async def get_model(model_id: int):
    return {
        "model_id": model_id,
        "name": f"AI Model {model_id}"
    }

@app.get("/search")
async def search_models(
    category: str,
    limit: int = 10
):
    return {
        "category": category,
        "limit": limit
    }

@app.get("/about")
async def about():
    return {
        "api_name": "AI Engineering API",
        "version": "0.0.1"
    }


from pydantic import BaseModel, Field

class PredictionRequest(BaseModel):
    text: str = Field(min_length=1, max_length=500)
    model: str = "sentiment-v1"
    temperature: float = Field(ge=0, le=1)


class PredictionResponse(BaseModel):
    input_text: str
    model: str
    prediction: str
    confidence: float


@app.post(
    "/predict",
    response_model=PredictionResponse
)
async def predict(request: PredictionRequest):
    return {
        "input_text": request.text,
        "model": request.model,
        "prediction": "positive",
        "confidence": 0.97
    }


from fastapi import Depends

def get_api_info():
    return {
        "name": "AI Engineering API",
        "version": "1.0.0"
    }


@app.get("/info")
async def info(
    api_info=Depends(get_api_info)
):
    return {
        "api_info": api_info
    }


import asyncio

@app.get("/async-task")
async def async_task():
    await asyncio.sleep(2)

    return {
        "message": "Task completed"
    }


async def fetch_data(name: str):
    await asyncio.sleep(2)
    return f"{name} completed"


@app.get("/batch")
async def batch_task():
    results = await asyncio.gather(
        fetch_data("Task A"),
        fetch_data("Task B"),
        fetch_data("Task C")
    )

    return {
        "results": results
    }

import time
from fastapi import BackgroundTasks

def process_in_background(task_name: str):
    time.sleep(3)
    print(f"Task '{task_name}' has completed.")


@app.post("/process")
async def process_task(task_name: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(process_in_background, task_name)
    return {
        "message": "Task scheduled",
        "task_name": task_name,
    }


from fastapi.responses import StreamingResponse

async def generate_tokens():
    tokens = [
    "Welcome ",
    "to ",
    "AI ",
    "Engineering!"
]

    for token in tokens:
        yield token
        await asyncio.sleep(1)

@app.get("/stream")
async def stream_response():
    return StreamingResponse(
        generate_tokens(),
        media_type="text/plain"
    )