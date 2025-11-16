import pandas as pd

def transform():
    print("Transforming data...")
    df = pd.read_csv('../data/extracted_data.csv')
    df['tax'] = df['amount'] * 0.05
    df.to_csv('../data/transformed_data.csv', index=False)
    print("Transformation complete")
    return df

if __name__ == "__main__":
    transform()
