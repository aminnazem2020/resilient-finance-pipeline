import pandas as pd

def test_no_missing():
    df = pd.read_csv('../data/transformed_data.csv')
    assert df.isnull().sum().sum() == 0, "Data quality issue: missing values"

if __name__ == "__main__":
    test_no_missing()
    print("Data quality check passed ✅")
