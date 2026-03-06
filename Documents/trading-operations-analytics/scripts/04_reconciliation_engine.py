import pandas as pd

trade = pd.read_csv("datasets/trades_dataset_v2.csv")
broker = pd.read_csv("datasets/broker_trades_dataset.csv")

df = pd.merge(trade, broker, on="trade_id", how="outer", suffixes=("_trade", "_broker"))

df["price_diff"] = df["price_trade"] - df["price_broker"]

df["status"] = "MATCH"

df.loc[df["price_diff"] != 0, "status"] = "PRICE_MISMATCH"
df.loc[df["price_broker"].isna(), "status"] = "MISSING_BROKER"
df.loc[df["price_trade"].isna(), "status"] = "MISSING_TRADE"

# lọc chỉ các trade có vấn đề
breaks = df[df["status"] != "MATCH"]

report = breaks[[
    "trade_id",
    "symbol_trade",
    "quantity_trade",
    "price_trade",
    "price_broker",
    "price_diff",
    "status"
]]

# --- Tạo summary dataframe ---
break_summary = breaks["status"].value_counts().reset_index()
break_summary.columns = ["status", "count"]

# Thêm dòng trống giữa data và summary
empty_row = pd.DataFrame([[""]*len(report.columns)], columns=report.columns)

# Ghi ra CSV
with open("reports/reconciliation_breaks_with_summary.csv", "w") as f:
    report.to_csv(f, index=False)
    f.write("\n")  # dòng trống
    f.write("Break Summary\n")
    break_summary.to_csv(f, index=False)