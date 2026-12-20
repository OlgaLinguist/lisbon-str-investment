# Notebook and documentation plan

| Notebook | Purpose | Main output |
|---|---|---|
| 01_data_collection.ipynb | Download Inside Airbnb snapshot, log date/URL/sha256 | data/raw/*, download_log.csv |
| 02_cleaning.ipynb | Filter Lisbon 1-bed entire homes, fix types and names, drop personal data | data/processed/listings_1bed_lisbon.csv, quality_report.csv |
| 03_eda.ipynb | Coverage and distributions per parish | parish_summary.csv, figures/01_listings_by_parish.png |
| 04_deeper_analysis.ipynb | Gross yield, licence filter, sensitivity | parish_yield.csv |
| 05_insights_recommendations.ipynb | 1–3 parishes + fallback | docs/recommendation.md |
| 06_final_charts.ipynb | Publication-ready charts | reports/figures/0X_*.png/pdf |
