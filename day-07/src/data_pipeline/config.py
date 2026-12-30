import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

DATASET_URL = os.getenv("DATASET_URL")

OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", "output"))

if not DATASET_URL:
    raise ValueError("DATASET_URL is not configured")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)