import pandas as pd
import sqlite3

def load():
    print("Loading data into reporting database...")
    df = pd.read_csv('../data/transformed_data.csv')
    conn = sqlite3.connect('../data/finance.db')
    df.to_sql('transactions', conn, if_exists='replace', index=False)
    print("Data loaded successfully")
    conn.close()

if __name__ == "__main__":
    load()
