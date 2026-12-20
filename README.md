# Where to buy a short-term rental apartment in Lisbon

Capstone project · Facultét School · Data Science, Module 7 · Olga Besedina

## Problem statement
A private investor with a budget of up to €400,000 wants to buy one 1-bedroom apartment in Lisbon and run it as a short-term rental (Alojamento Local, AL). Since 6 Dec 2025 Lisbon's amended Local Lodging Regulation (RMAL) blocks or restricts new AL licences in containment areas, and purchase prices are at record levels. **Decision supported:** in which of Lisbon's 24 parishes to buy — or whether to switch to long-term rental.

## Dataset
| Source | Scope | Collected | Where |
|---|---|---|---|
| [Inside Airbnb – Lisbon](https://insideairbnb.com/get-the-data/) | All listings, Lisbon metro area, snapshot 19 Sep 2026 | 20 Dec 2026 | `data/raw/` (downloaded by notebook 01) |
| Câmara Municipal de Lisboa – RMAL containment areas | 24 parishes | to collect | `data/external/rmal_zones.csv` |
| INE – median sale price €/m² by parish | 24 parishes | to collect | `data/external/ine_sale_price_m2.csv` |

Analysis dataset: `data/processed/listings_1bed_lisbon.csv` — 5,983 entire-home 1-bedroom listings in the municipality of Lisbon.
Data dictionary: [docs/data_dictionary.md](docs/data_dictionary.md).

## Setup
```bash
git clone <repository-url>
cd lisbon-str-investment
python3.12 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## How to run
Run the notebooks in this order (Jupyter: *Kernel → Restart & Run All* for each):

1. `notebooks/01_data_collection.ipynb` – downloads raw data, writes `data/raw/download_log.csv`
2. `notebooks/02_cleaning.ipynb` – builds `data/processed/listings_1bed_lisbon.csv` + quality report
3. `notebooks/03_eda.ipynb` – parish summary + `reports/figures/01_listings_by_parish.png`
4. `notebooks/04_deeper_analysis.ipynb` – yield per parish (planned)
5. `notebooks/05_insights_recommendations.ipynb` – recommendation (planned)
6. `notebooks/06_final_charts.ipynb` – final figures (planned)

Or from the terminal: `for n in notebooks/0*.ipynb; do jupyter nbconvert --to notebook --execute --inplace "$n"; done`

## Project structure
```
lisbon-str-investment/
├─ data/
│  ├─ raw/          # original downloads, read-only (not in git)
│  ├─ processed/    # cleaned analysis tables (not in git, rebuilt by notebooks)
│  └─ external/     # manually collected tables (RMAL zones, INE prices)
├─ notebooks/       # 01–06, run in order
├─ src/             # reusable code: paths.py, data_utils.py
├─ reports/
│  ├─ figures/      # exported charts (PNG/PDF)
│  └─ bi_exports/   # Power BI files and dashboard PDF
├─ docs/            # project brief, data dictionary, source plan, quality log
├─ requirements.txt # pinned versions
└─ README.md
```

## Key findings (preliminary, from EDA of the Sep 2026 snapshot)
1. The historic centre dominates supply and demand: Santa Maria Maior and Misericórdia hold 44% of 1-bed listings (2,617 of 5,983) and have the highest median occupancy (108 and 96 nights/year) and revenue (€16.1k and €14.8k/year).
2. São Vicente is the strongest candidate next to the centre: 102 median nights and €13.1k median revenue at a lower nightly price (€124 vs €143–148).
3. The market is professional: 77% of 1-bed listings belong to hosts with 2+ listings; 4 of 24 parishes have fewer than 30 listings and are flagged as low sample.

*Yield and licence status are not included yet — they need INE prices and RMAL zones (`data/external/`).*

## BI dashboard
Planned: `reports/bi_exports/lisbon_str_dashboard.pbix` (Power BI) built on `data/processed/parish_summary.csv`, exported to `reports/figures/dashboard.pdf`.
