from __future__ import annotations
from datetime import datetime, timezone
from pathlib import Path
from common.config import load_json_config, load_yaml_config
def utc_ts() -> str:
    return datetime.now(timezone.utc).isoformat()
def expected_columns_for_dataset(dataset_name: str) -> list[str]:
    cfg = load_yaml_config("datasets.yaml")
    for ds in cfg["datasets"]:
        if ds["name"] == dataset_name:
            return ds["critical_columns"]
    raise KeyError(dataset_name)
def thresholds() -> dict[str, float]:
    return load_json_config("thresholds.json")
def list_local_dataset_paths(input_dir: str) -> dict[str, Path]:
    p = Path(input_dir); return {f.stem: f for f in p.glob("*.csv")}
def safe_div(numerator: float, denominator: float) -> float:
    return 0.0 if denominator == 0 else numerator / denominator
