"""Project paths, relative to the repository root (works from any notebook)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
DATA_EXTERNAL = ROOT / "data" / "external"
FIGURES = ROOT / "reports" / "figures"
BI_EXPORTS = ROOT / "reports" / "bi_exports"
DOCS = ROOT / "docs"

for _p in (DATA_RAW, DATA_PROCESSED, DATA_EXTERNAL, FIGURES, BI_EXPORTS, DOCS):
    _p.mkdir(parents=True, exist_ok=True)
