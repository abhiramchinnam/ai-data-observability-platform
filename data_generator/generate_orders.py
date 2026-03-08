from __future__ import annotations
import random
import pandas as pd
from data_generator.shared import ORDER_STATUSES, random_ts
def generate_orders(n: int = 1000) -> pd.DataFrame:
    rows=[]
    for i in range(n):
        rows.append({
            "order_id": f"O-{100000+i}",
            "customer_id": f"C-{random.randint(1000,3000)}",
            "product_id": f"P-{random.randint(1,300)}",
            "quantity": random.randint(1,5),
            "amount": round(random.uniform(10,500), 2),
            "status": random.choice(ORDER_STATUSES),
            "order_time": random_ts(),
        })
    return pd.DataFrame(rows)
