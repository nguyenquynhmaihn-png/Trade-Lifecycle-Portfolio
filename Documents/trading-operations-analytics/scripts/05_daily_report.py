import pandas as pd

df = pd.read_csv("datasets/trades_dataset_v2.csv")
df["trade_value"] = df["price"] * df["quantity"]

report = {
    "total_trades": len(df),
    "total_volume": df["quantity"].sum(),
    "total_notional": df["trade_value"].sum(),
    "top_asset": df["symbol"].value_counts().idxmax()
}

print("Daily Trading Report:")
print(report)

# Lưu report
pd.DataFrame([report]).to_csv("reports/daily_trading_report.csv", index=False)