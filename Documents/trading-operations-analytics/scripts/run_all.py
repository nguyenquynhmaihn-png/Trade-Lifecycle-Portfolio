# run_all.py
import subprocess
import os

# Define script paths
scripts = [
    "01_trade_analysis.py",
    "02_position_engine.py",
    "03_pnl_engine.py",
    "04_reconciliation_engine.py",
    "05_daily_report.py",
    "06_dashboard.py"
]

scripts_folder = "scripts"

# Run each script
for script in scripts:
    script_path = os.path.join(scripts_folder, script)
    print(f"\n=== Running {script} ===\n")
    subprocess.run(["python3", script_path])