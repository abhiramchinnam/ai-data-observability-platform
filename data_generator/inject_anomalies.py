from __future__ import annotations
import pandas as pd
def apply_anomaly(datasets: dict[str, pd.DataFrame], anomaly: str) -> dict[str, pd.DataFrame]:
    if anomaly == "none":
        return datasets
    if anomaly == "row_drop":
        datasets["orders"] = datasets["orders"].sample(frac=0.1, random_state=42).reset_index(drop=True)
    elif anomaly == "null_spike":
        idx = datasets["payments"].sample(frac=0.35, random_state=42).index
        datasets["payments"].loc[idx, "payment_status"] = None
    elif anomaly == "duplicates":
        dup = datasets["orders"].sample(frac=0.2, random_state=42)
        datasets["orders"] = pd.concat([datasets["orders"], dup], ignore_index=True)
    elif anomaly == "schema_drift":
        datasets["orders"] = datasets["orders"].rename(columns={"amount":"order_amount"})
    elif anomaly == "freshness_delay":
        datasets["inventory"]["updated_at"] = "2024-01-01T00:00:00+00:00"
    elif anomaly == "revenue_spike":
        idx = datasets["orders"].sample(frac=0.15, random_state=42).index
        datasets["orders"].loc[idx, "amount"] = datasets["orders"].loc[idx, "amount"] * 10
    else:
        raise ValueError(f"Unsupported anomaly: {anomaly}")
    return datasets
