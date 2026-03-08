from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
from common.io import ensure_dir
from glue_jobs.utils import expected_columns_for_dataset
def main() -> None:
    p=argparse.ArgumentParser()
    p.add_argument("--input-dir", required=True)
    p.add_argument("--output-dir", required=True)
    p.add_argument("--quarantine-dir", required=True)
    args=p.parse_args()
    in_dir=Path(args.input_dir); out_dir=Path(args.output_dir); q_dir=Path(args.quarantine_dir)
    for dataset_dir in in_dir.iterdir():
        if not dataset_dir.is_dir(): continue
        name = dataset_dir.name
        df = pd.read_parquet(dataset_dir / "data.parquet")
        missing = [c for c in expected_columns_for_dataset(name) if c not in df.columns]
        if missing:
            ensure_dir(q_dir / name)
            df.to_parquet(q_dir / name / "schema_drift.parquet", index=False)
            print(f"Schema drift quarantined for {name}: {missing}")
            continue
        cleaned = df.drop_duplicates().copy()
        ensure_dir(out_dir / name)
        cleaned.to_parquet(out_dir / name / "data.parquet", index=False)
        print(f"Silver written: {out_dir/name/'data.parquet'}")
if __name__ == "__main__":
    main()
