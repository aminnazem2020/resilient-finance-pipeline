import pandas as pd

def test_extract():
    df = pd.read_csv('../data/extracted_data.csv')
    assert len(df) > 0, "Extract failed: no data extracted"

def test_transform():
    df = pd.read_csv('../data/transformed_data.csv')
    assert 'tax' in df.columns, "Transform failed: 'tax' column missing"

if __name__ == "__main__":
    test_extract()
    test_transform()
    print("All ETL tests passed ✅")
