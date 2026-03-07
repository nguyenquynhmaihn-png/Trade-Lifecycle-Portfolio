# Trade Lifecycle Portfolio

## Overview

This portfolio simulates a **full trading operations workflow**, showing that I understand **trade lifecycle, PnL, position tracking, reconciliation, and automation tasks** that a trading operations analyst performs.  

Simulated dataset includes 1,200 internal trades and 1,170 broker trades.
Injected reconciliation breaks:
- 50 price mismatches
- 30 missing broker trades
**Key focus:**

- Understanding **logic behind each workflow step**
- Debugging data and code to ensure accuracy
- Using **Python + pandas** to process trading datasets
- Generating **reports & dashboards** like a real trading firm

---

## Trade Lifecycle Simulated

1. **Trade Capture / Ingestion**  
   Trades are ingested from internal CSV datasets (`trades_dataset_v2.csv`) and broker confirmation files (`broker_trades_dataset_v2.csv`).

2. **Position Calculation**  
   Using signed quantities (`BUY` = +, `SELL` = -), we calculate **net positions per asset**.

3. **PnL Calculation**  
   Combining **positions** and **market prices**, we calculate **unrealized PnL**. This demonstrates understanding of **exposure, mark-to-market, and PnL fundamentals**.

4. **Reconciliation**  
   Internal trades are **matched against broker trades**, identifying:

   - **Price mismatches**  
   - **Missing trades on broker or internal side**

   Breaks are summarized to show **how exceptions propagate in real operations**.

5. **Daily Trading Report**  
   Summarizes:

   - Total trades  
   - Trading volume & notional  
   - Top traded assets  

6. **Dashboard**  
   Combines **PnL, positions, and reconciliation summary** into one CSV, simulating **EOD (End-of-Day) operations reporting**.

---

## How to Run

1. Install dependencies:

```bash
pip install pandas

python scripts/run_all.py

This will generate all reports and dashboard in reports/ folder.

Understanding & Debugging

This project emphasizes reading, understanding, and debugging logic, not just writing code:

Trade lifecycle: From ingestion → position → PnL → reconciliation → reporting

Key logic points:

Signed quantity = + for BUY, - for SELL

Net position = sum(signed_qty) per asset

Unrealized PnL = (market_price – avg_price) * net_position

Break detection = price_diff ≠ 0 or missing trades

Debugging approach:

Always inspect df.head() and df.columns after each merge or calculation

Use print() or CSV outputs to verify intermediate results

Check for missing or mismatched data before downstream calculations
