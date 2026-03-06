import pandas as pd

# Load PnL + positions
pnl = pd.read_csv("datasets/market_prices_v2.csv")  # bạn có thể merge như bước 3
positions = pd.read_csv("datasets/trades_dataset_v2.csv")  # hoặc load position summary
breaks = pd.read_csv("reports/reconciliation_breaks_with_summary.csv")

# Ví dụ tạo dashboard đơn giản
dashboard = {
    "total_trades": len(pd.read_csv("datasets/trades_dataset_v2.csv")),
    "matched_trades": len(pd.read_csv("datasets/trades_dataset_v2.csv")) - len(breaks),
    "breaks_count": len(breaks),
    "price_mismatch": len(breaks[breaks["status"]=="PRICE_MISMATCH"]),
    "missing_broker": len(breaks[breaks["status"]=="MISSING_BROKER"]),
    "missing_trade": len(breaks[breaks["status"]=="MISSING_TRADE"])
}

pd.DataFrame([dashboard]).to_csv("reports/dashboard.csv", index=False)
print("Dashboard saved")
print(dashboard)