from __future__ import annotations
import argparse
from pathlib import Path
from common.io import ensure_dir, write_csv
from data_generator.generate_inventory import generate_inventory
from data_generator.generate_orders import generate_orders
from data_generator.generate_payments import generate_payments
from data_generator.generate_users import generate_users
from data_generator.inject_anomalies import apply_anomaly
def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--anomaly", default="none", choices=["none","row_drop","null_spike","duplicates","schema_drift","freshness_delay","revenue_spike"])
    args = parser.parse_args()
    out = Path(args.output_dir); ensure_dir(out)
    orders = generate_orders(); payments = generate_payments(orders); inventory = generate_inventory(); users = generate_users()
    datasets = apply_anomaly({"orders":orders,"payments":payments,"inventory":inventory,"users":users}, args.anomaly)
    for name, df in datasets.items():
        write_csv(df, out / f"{name}.csv")
    print(f"Generated data at {out} anomaly={args.anomaly}")
if __name__ == "__main__":
    main()
