"""Reusable helpers for loading and cleaning Inside Airbnb data."""
import hashlib
import urllib.request
from datetime import date

import pandas as pd

SNAPSHOT = "2026-09-19"
BASE_URL = f"https://data.insideairbnb.com/portugal/lisbon/lisbon/{SNAPSHOT}"
SOURCES = {
    "listings.csv.gz": f"{BASE_URL}/data/listings.csv.gz",
    "neighbourhoods.geojson": f"{BASE_URL}/visualisations/neighbourhoods.geojson",
}

# Inside Airbnb drops Portuguese accents in parish names; map to official names.
PARISH_NAMES = {
    "Alcntara": "Alcântara", "Belm": "Belém", "Misericrdia": "Misericórdia",
    "Parque das Naes": "Parque das Nações", "Penha de Frana": "Penha de França",
    "Santo Antnio": "Santo António", "So Domingos de Benfica": "São Domingos de Benfica",
    "So Vicente": "São Vicente",
}

# Columns with personal data about hosts: never kept in processed data.
PERSONAL_COLUMNS = [
    "host_name", "host_url", "host_about", "host_thumbnail_url", "host_picture_url",
    "host_profile_url", "host_location", "host_neighbourhood", "picture_url", "listing_url",
]


def download(url, path):
    """Download a file once (raw data is never overwritten) and return a log row."""
    if not path.exists():
        urllib.request.urlretrieve(url, path)
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    return {"file": path.name, "url": url, "downloaded_on": date.today().isoformat(),
            "bytes": path.stat().st_size, "sha256": sha}


def parse_price(series):
    """'$1,234.00' / '€134' -> 1234.0; empty -> NaN."""
    return pd.to_numeric(series.astype(str).str.replace(r"[^0-9.]", "", regex=True), errors="coerce")


def fix_parish(series):
    return series.replace(PARISH_NAMES)
