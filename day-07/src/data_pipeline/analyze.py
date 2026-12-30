import matplotlib.pyplot as plt
import seaborn as sns

from .config import OUTPUT_DIR
from .logger import setup_logger

logger = setup_logger()


def analyze_data(df):
    logger.info("Starting data analysis...")

    # Basic statistics
    total_passengers = len(df)
    survival_rate = df["Survived"].mean() * 100
    average_age = df["Age"].mean()

    # Survival by gender
    gender_survival = df.groupby("Sex")["Survived"].mean() * 100

    # Survival by passenger class
    class_survival = df.groupby("Pclass")["Survived"].mean() * 100

    # Print results
    print("\n========== TITANIC ANALYSIS ==========")

    print(f"Total passengers: {total_passengers}")
    print(f"Survival rate: {survival_rate:.2f}%")
    print(f"Average age: {average_age:.2f}")

    print("\nSurvival by gender:")
    print(gender_survival)

    print("\nSurvival by passenger class:")
    print(class_survival)

    # Create charts directory
    charts_dir = OUTPUT_DIR / "charts"
    charts_dir.mkdir(parents=True, exist_ok=True)

    # 1. Age distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(df["Age"], kde=True)
    plt.title("Passenger Age Distribution")
    plt.savefig(charts_dir / "age_distribution.png")
    plt.close()

    # 2. Survival by gender
    plt.figure(figsize=(8, 5))
    sns.barplot(x=gender_survival.index, y=gender_survival.values)
    plt.title("Survival Rate by Gender")
    plt.ylabel("Survival Rate (%)")
    plt.savefig(charts_dir / "gender_survival.png")
    plt.close()

    # 3. Survival by passenger class
    plt.figure(figsize=(8, 5))
    sns.barplot(x=class_survival.index, y=class_survival.values)
    plt.title("Survival Rate by Passenger Class")
    plt.ylabel("Survival Rate (%)")
    plt.savefig(charts_dir / "class_survival.png")
    plt.close()

    logger.info("Charts generated successfully.")

    # Return analysis results
    return {
        "total_passengers": total_passengers,
        "survival_rate": survival_rate,
        "average_age": average_age,
        "gender_survival": gender_survival,
        "class_survival": class_survival,
    }