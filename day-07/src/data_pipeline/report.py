from .config import OUTPUT_DIR
from .logger import setup_logger

logger = setup_logger()


def generate_report(results):
    logger.info("Generating summary report...")

    report_path = OUTPUT_DIR / "summary_report.txt"

    with open(report_path, "w", encoding="utf-8") as file:

        file.write("========== TITANIC ANALYSIS REPORT ==========\n\n")

        file.write(f"Total passengers: {results['total_passengers']}\n")
        file.write(f"Survival rate: {results['survival_rate']:.2f}%\n")
        file.write(f"Average age: {results['average_age']:.2f}\n")

        file.write("\nSurvival by gender:\n")
        file.write(results["gender_survival"].to_string())

        file.write("\n\nSurvival by passenger class:\n")
        file.write(results["class_survival"].to_string())

    logger.info("Report saved to %s", report_path)

    return report_path