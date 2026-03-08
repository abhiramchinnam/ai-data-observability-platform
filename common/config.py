from __future__ import annotations
import json, os
from pathlib import Path
from typing import Any
import yaml
from dotenv import load_dotenv
load_dotenv()
REPO_ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = REPO_ROOT / "config"
def load_json_config(filename: str) -> dict[str, Any]:
    with open(CONFIG_DIR / filename, "r", encoding="utf-8") as f:
        return json.load(f)
def load_yaml_config(filename: str) -> dict[str, Any]:
    with open(CONFIG_DIR / filename, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)
def env(name: str, default: str | None = None) -> str | None:
    return os.getenv(name, default)
