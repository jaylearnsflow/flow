
import pandas as pd

from data_pipeline.analyze import analyze_data


def test_analyze_data_returns_correct_results():
    data = pd.DataFrame({
        "Survived": [1, 0, 1, 0],
        "Age": [20, 30, 40, 50],
        "Sex": ["female", "male", "female", "male"],
        "Pclass": [1, 3, 1, 3],
    })

    results = analyze_data(data)

    assert results["total_passengers"] == 4
    assert results["survival_rate"] == 50.0
    assert results["average_age"] == 35.0
