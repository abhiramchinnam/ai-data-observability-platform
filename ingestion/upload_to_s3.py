from __future__ import annotations
import argparse
from pathlib import Path
from common.aws import s3_client
def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--local-dir", required=True)
    p.add_argument("--bucket", required=True)
    p.add_argument("--prefix", default="raw")
    p.add_argument("--run-id", required=True)
    args = p.parse_args()
    s3 = s3_client()
    local_dir = Path(args.local_dir)
    for path in local_dir.glob("*.csv"):
        dataset = path.stem
        key = f"{args.prefix}/{dataset}/run_id={args.run_id}/{path.name}"
        s3.upload_file(str(path), args.bucket, key)
        print(f"Uploaded {path} -> s3://{args.bucket}/{key}")
if __name__ == "__main__":
    main()
