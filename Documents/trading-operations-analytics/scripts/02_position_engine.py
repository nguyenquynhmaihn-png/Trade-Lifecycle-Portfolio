import pandas as pd

df = pd.read_csv("datasets/trades_dataset_v2.csv")

df["signed_qty"] = df.apply(
    lambda row: row["quantity"] if row["side"] == "BUY" else -row["quantity"],
    axis=1
)

positions = df.groupby("symbol")["signed_qty"].sum()

print("Net Positions:")
print(positions)