from __future__ import annotations
import random
import pandas as pd
from data_generator.shared import WAREHOUSES, random_ts
def generate_inventory(n: int = 500) -> pd.DataFrame:
    rows=[]
    for i in range(n):
        rows.append({
            "inventory_event_id": f"INV-{300000+i}",
            "product_id": f"P-{random.randint(1,300)}",
            "warehouse_id": random.choice(WAREHOUSES),
            "stock_level": random.randint(0,1000),
            "updated_at": random_ts(),
        })
    return pd.DataFrame(rows)
