from __future__ import annotations
import random
from datetime import datetime, timedelta, timezone
COUNTRIES = ["US", "CA", "UK", "IN", "DE"]
DEVICE_TYPES = ["ios", "android", "web"]
PAYMENT_METHODS = ["card", "wallet", "upi", "paypal"]
ORDER_STATUSES = ["placed", "confirmed", "shipped", "delivered", "cancelled"]
PAYMENT_STATUSES = ["success", "failed", "pending"]
WAREHOUSES = ["WH-1", "WH-2", "WH-3"]
def random_ts(hours_back: int = 24) -> str:
    now = datetime.now(timezone.utc)
    delta = timedelta(minutes=random.randint(0, hours_back * 60))
    return (now - delta).isoformat()
