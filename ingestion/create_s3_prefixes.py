from __future__ import annotations
import argparse
from common.aws import s3_client
from common.config import load_yaml_config
def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--bucket", required=True)
    args = p.parse_args()
    cfg = load_yaml_config("app_config.yaml")
    s3 = s3_client()
    for prefix in cfg["default_bucket_prefixes"]:
        s3.put_object(Bucket=args.bucket, Key=f"{prefix}/.keep", Body=b"")
        print(f"Created s3://{args.bucket}/{prefix}/")
if __name__ == "__main__":
    main()
