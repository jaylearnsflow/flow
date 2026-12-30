
import pandas as pd

from data_pipeline.clean import clean_data


def test_clean_data_removes_duplicates_and_fills_missing_values(tmp_path):
    data = pd.DataFrame({
        "Age": [20, None, 20],
        "Name": ["Alice", "Bob", "Alice"],
    })

    input_path = tmp_path / "input.csv"
    data.to_csv(input_path, index=False)

    cleaned = clean_data(input_path)

    assert len(cleaned) == 2
    assert cleaned["Age"].isnull().sum() == 0
    assert cleaned["Name"].isnull().sum() == 0
