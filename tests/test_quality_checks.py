import pandas as pd
from glue_jobs.data_quality_job import build_metrics_for_dataset
def test_build_metrics_for_orders():
    df = pd.DataFrame({"order_id":["1","2"],"customer_id":["c1","c2"],"product_id":["p1","p2"],"quantity":[1,2],"amount":[10.0,20.0],"status":["placed","delivered"],"order_time":["2026-03-07T00:00:00+00:00","2026-03-07T01:00:00+00:00"]})
    metrics = build_metrics_for_dataset("run_1","orders",df)
    assert any(m["metric_name"]=="row_count" for m in metrics)
