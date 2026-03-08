from __future__ import annotations
import random
import pandas as pd
from data_generator.shared import COUNTRIES, DEVICE_TYPES, random_ts
def generate_users(n: int = 300) -> pd.DataFrame:
    rows=[]
    for i in range(n):
        rows.append({
            "user_id": f"U-{400000+i}",
            "signup_date": random_ts(24*90),
            "country": random.choice(COUNTRIES),
            "device_type": random.choice(DEVICE_TYPES),
        })
    return pd.DataFrame(rows)
