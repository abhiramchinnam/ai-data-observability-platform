from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
from common.io import ensure_dir
def main() -> None:
    p=argparse.ArgumentParser()
    p.add_argument("--silver-dir", required=True)
    p.add_argument("--gold-dir", required=True)
    args=p.parse_args()
    silver=Path(args.silver_dir); gold=Path(args.gold_dir)
    orders = pd.read_parquet(silver/"orders"/"data.parquet")
    payments = pd.read_parquet(silver/"payments"/"data.parquet")
    users = pd.read_parquet(silver/"users"/"data.parquet")
    daily_sales = orders.groupby("status", dropna=False)["amount"].agg(["count","sum","mean"]).reset_index()
    order_payment_summary = orders.merge(payments, on="order_id", how="left", suffixes=("_order","_payment"))
    user_signup_metrics = users.groupby("country", dropna=False)["user_id"].count().reset_index(name="signup_count")
    for name in ["daily_sales","order_payment_summary","user_signup_metrics"]: ensure_dir(gold/name)
    daily_sales.to_parquet(gold/"daily_sales"/"data.parquet", index=False)
    order_payment_summary.to_parquet(gold/"order_payment_summary"/"data.parquet", index=False)
    user_signup_metrics.to_parquet(gold/"user_signup_metrics"/"data.parquet", index=False)
    print("Gold outputs written.")
if __name__ == "__main__":
    main()
