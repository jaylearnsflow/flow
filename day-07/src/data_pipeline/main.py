from .download import download_dataset
from .clean import clean_data
from .analyze import analyze_data
from .report import generate_report
from .logger import setup_logger


logger = setup_logger()


def main():
    try:
        logger.info("Starting data pipeline...")

        # Step 1: Download
        raw_path = download_dataset()

        # Step 2: Clean
        cleaned_df = clean_data(raw_path)

        # Step 3: Analyze
        results = analyze_data(cleaned_df)

        # Step 4: Generate report
        report_path = generate_report(results)

        logger.info("Pipeline completed successfully!")
        logger.info("Report location: %s", report_path)

    except Exception:
        logger.exception("Pipeline failed")
        raise


if __name__ == "__main__":
    main()