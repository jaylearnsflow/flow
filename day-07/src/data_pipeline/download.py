import requests

from .config import DATASET_URL, OUTPUT_DIR
from .logger import setup_logger

logger = setup_logger()


def download_dataset():
    output_path = OUTPUT_DIR / "raw_data.csv"

    logger.info("Starting dataset download...")

    try:
        response = requests.get(DATASET_URL, timeout=30)
        response.raise_for_status()

        output_path.write_bytes(response.content)

        logger.info("Dataset downloaded successfully: %s", output_path)

        return output_path

    except requests.RequestException:
        logger.exception("Dataset download failed")
        raise