import pandas as pd

from .config import OUTPUT_DIR
from .logger import setup_logger

logger = setup_logger()


def clean_data(input_path):
    logger.info("Loading dataset...")

    df = pd.read_csv(input_path)

    logger.info("Original shape: %s", df.shape)

    # Check missing values
    logger.info("Missing values:\n%s", df.isnull().sum())

    # Remove duplicate rows
    duplicates = df.duplicated().sum()
    df = df.drop_duplicates()

    logger.info("Removed %s duplicate rows", duplicates)

    # Drop columns with more than 50% missing values
    threshold = 0.5

    columns_to_drop = df.columns[
        df.isnull().mean() > threshold
    ]

    df = df.drop(columns=columns_to_drop)

    logger.info("Dropped columns: %s", list(columns_to_drop))

    # Fill missing values
    for column in df.columns:

        if df[column].isnull().sum() > 0:

            if pd.api.types.is_numeric_dtype(df[column]):
                df[column] = df[column].fillna(df[column].median())

            else:
                mode = df[column].mode()

                if not mode.empty:
                    df[column] = df[column].fillna(mode.iloc[0])

    # Save cleaned dataset
    output_path = OUTPUT_DIR / "cleaned_data.csv"

    df.to_csv(output_path, index=False)

    logger.info("Cleaned dataset shape: %s", df.shape)
    logger.info("Cleaned dataset saved to %s", output_path)

    return df