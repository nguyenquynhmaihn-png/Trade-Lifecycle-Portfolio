import pandas as pd

df = pd.read_csv("datasets/trades_dataset_v2.csv")

print("First trades:")
print(df.head())

print("\nTotal number of trades:")
print(len(df))

print("\nTrades per asset:")
print(df["symbol"].value_counts())