# Raw data

| File | Source | Snapshot | Size | In the repository? |
|---|---|---|---|---|
| listings.csv.gz | https://data.insideairbnb.com/portugal/lisbon/lisbon/2026-09-19/data/listings.csv.gz | 19 Sep 2026 | 14.1 MB | No — contains host names (personal data). Downloaded automatically by `notebooks/00_raw_data_eda.ipynb` and `01_data_collection.ipynb` |
| listings_sample_300_no_personal.csv | 300 random listings from the municipality of Lisbon, taken from the file above; host columns and free-text fields (name, description) removed because they can contain names, e-mails and phone numbers | 19 Sep 2026 | 0.6 MB | Yes — for a quick look only |

Manual download (if needed): open https://insideairbnb.com/get-the-data/, find **Lisbon, Lisbon, Portugal**, download `listings.csv.gz` (detailed listings) and save it here without unzipping or renaming.

SHA-256 of the file used in the analysis: `data/raw/download_log.csv` (written by notebook 01).

Rule: files in this folder are never edited. Cleaned data goes to `data/processed/`.
