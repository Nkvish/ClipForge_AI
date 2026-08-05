from pathlib import Path
from dotenv import load_dotenv
import yaml
import os

load_dotenv()

ROOT = Path(__file__).resolve().parent

with open(ROOT / "config.yaml", "r", encoding="utf-8") as f:
    CONFIG = yaml.safe_load(f)

GOOGLE_SHEET_ID = os.getenv("GOOGLE_SHEET_ID")
GOOGLE_SHEET_TAB = os.getenv("GOOGLE_SHEET_TAB")