from __future__ import annotations
import random
import pandas as pd
from data_generator.shared import PAYMENT_METHODS, PAYMENT_STATUSES, random_ts
def generate_payments(orders_df: pd.DataFrame) -> pd.DataFrame:
    rows=[]
    for i, row in enumerate(orders_df.itertuples(index=False), start=1):
        rows.append({
            "payment_id": f"PM-{200000+i}",
            "order_id": row.order_id,
            "payment_method": random.choice(PAYMENT_METHODS),
            "payment_status": random.choices(PAYMENT_STATUSES, weights=[0.9,0.05,0.05])[0],
            "amount": row.amount,
            "payment_time": random_ts(),
        })
    return pd.DataFrame(rows)
