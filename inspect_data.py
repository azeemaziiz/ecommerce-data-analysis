import pandas as pd
import os

DATA_DIR = 'ecommerce-data'

def inspect_columns():
    files = ['products.csv', 'order_items.csv', 'orders.csv']
    for f in files:
        try:
            df = pd.read_csv(os.path.join(DATA_DIR, f), nrows=5)
            print(f"Columns in {f}: {list(df.columns)}")
        except Exception as e:
            print(f"Error reading {f}: {e}")

if __name__ == "__main__":
    inspect_columns()
