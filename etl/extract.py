import pandas as pd

def extract():
    print("Extracting synthetic transaction data...")
    df = pd.read_csv('../data/synthetic_transactions.csv')
    print(f"Extracted {len(df)} rows")
    df.to_csv('../data/extracted_data.csv', index=False)
    return df

if __name__ == "__main__":
    extract()
