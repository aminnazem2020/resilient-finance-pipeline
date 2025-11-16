import pandas as pd

def check_anomalies():
    df = pd.read_csv('../data/transformed_data.csv')
    if df['amount'].max() > 10000:
        print("🚨 High transaction detected!")
    if df.isnull().sum().sum() > 0:
        print("🚨 Missing values detected!")
    print("Monitoring complete")

if __name__ == "__main__":
    check_anomalies()
