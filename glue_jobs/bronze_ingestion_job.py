from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
from common.io import ensure_dir
from glue_jobs.utils import list_local_dataset_paths, utc_ts
def main() -> None:
    p=argparse.ArgumentParser()
    p.add_argument("--input-dir", required=True)
    p.add_argument("--output-dir", required=True)
    p.add_argument("--run-id", required=True)
    args=p.parse_args()
    out=Path(args.output_dir)
    for dataset_name, path in list_local_dataset_paths(args.input_dir).items():
        df = pd.read_csv(path)
        df["ingested_at"] = utc_ts()
        df["run_id"] = args.run_id
        ds_out = out / dataset_name
        ensure_dir(ds_out)
        df.to_parquet(ds_out / "data.parquet", index=False)
        print(f"Bronze written: {ds_out/'data.parquet'}")
if __name__ == "__main__":
    main()
