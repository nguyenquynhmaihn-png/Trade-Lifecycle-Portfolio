import pandas as pd

trades = pd.read_csv("datasets/trades_dataset_v2.csv")
market = pd.read_csv("datasets/market_prices_v2.csv")

trades["trade_value"] = trades["price"] * trades["quantity"]

avg_price = trades.groupby("symbol")["trade_value"].sum() / trades.groupby("symbol")["quantity"].sum()

positions = trades.groupby("symbol").apply(
    lambda x: (x["quantity"] if x["side"].eq("BUY").all() else x["quantity"]).sum()
)

summary = pd.DataFrame({
    "avg_price": avg_price,
})

summary["position"] = trades.groupby("symbol").apply(
    lambda x: (x["quantity"] * (x["side"] == "BUY").astype(int) -
               x["quantity"] * (x["side"] == "SELL").astype(int)).sum()
)

summary = summary.merge(market, on="symbol")

summary["unrealized_pnl"] = (summary["market_price"] - summary["avg_price"]) * summary["position"]

print(summary)