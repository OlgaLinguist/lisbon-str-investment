# Where to buy a short-term rental apartment in Lisbon

Capstone project · Facultét School · Data Science, Module 7 · Olga Besedina · 20 December 2026

## Project overview
This project helps a private investor choose where in Lisbon to buy a 1-bedroom apartment for short-term rental (Alojamento Local, AL). It uses public Airbnb data to compare Lisbon's 24 parishes by nightly price, occupancy, estimated revenue and competition. In the next steps the rental income will be compared with purchase prices to estimate a gross yield per parish. Parishes where Lisbon's rules do not allow new AL licences will be excluded. The result will be a ranked list of parishes and a clear recommendation.

## Problem statement
The investor has a budget of up to €400,000 and wants to buy one 1-bedroom apartment and rent it to tourists. Since 6 December 2025 the amended Lisbon Local Lodging Regulation (RMAL) blocks new AL licences in absolute containment areas and allows them only by exception in relative containment areas. At the same time, purchase prices are at record levels (Lisbon median €4,875/m² in 2025, INE via idealista). Buying in the wrong parish can mean no licence or a low return, so the investor needs data to decide where buying still makes sense, or whether long-term rental is the better option.

## Dataset
The main dataset is the Inside Airbnb snapshot for Lisbon from 19 September 2026 (`listings.csv.gz`, https://insideairbnb.com/get-the-data/). It contains **25,020 listings and 90 columns** for the whole Lisbon metropolitan area; 17,153 listings are in the municipality of Lisbon, and the project segment (entire home, 1 bedroom) has **5,983 listings in 24 parishes**. Important fields are `neighbourhood_cleansed` (parish), `room_type`, `bedrooms`, `price`, `estimated_occupancy_l365d`, `estimated_revenue_l365d`, `calculated_host_listings_count` and `license`.

Known limitations: occupancy and revenue are estimates based on reviews, not real bookings; `price` is text and is missing for about 12% of listings; 13 columns are completely empty; parish names have lost their accents; it is a single snapshot. Two more sources are planned: RMAL containment zones from the Lisbon City Council and INE median sale prices (€/m²) by parish.

The raw file is not stored in this repository because it contains host names and other personal data, and it is 14 MB. Notebooks `00_raw_data_eda` and `01_data_collection` download it automatically; see `data/raw/README.md`. A 300-row sample without personal columns and free-text fields is included for a quick look.

## Target audience or user
The primary user is a private investor who wants to buy one apartment for short-term rental in Lisbon. The results can also be useful for real-estate agents who advise such buyers and for small property managers who choose where to grow.

## Key analysis questions
1. In which parishes can a new AL licence still be obtained under the RMAL rules in force?
2. What is the median nightly price of a 1-bedroom entire home in each parish?
3. How many nights per year is a typical 1-bedroom booked in each parish?
4. What gross yield can the investor expect in each parish (annual revenue divided by purchase price)?
5. How strong is the competition, and what share of listings belongs to professional hosts?

## Planned deliverables
- A cleaned analysis dataset of 1-bedroom entire-home listings (`data/processed/`).
- Notebooks: EDA (this draft), cleaning, yield and sensitivity analysis, final charts.
- A ranked table of the 24 parishes with price, occupancy, revenue, gross yield and licence status.
- A Power BI dashboard with the parish comparison, exported to PDF.
- A short presentation (up to 10 slides) with the recommendation of 1–3 parishes and a fallback option.

## Current progress
Already complete: the project brief, success criteria and source plan (Lesson 1); the repository structure, pinned environment and data dictionary (Lesson 2); and the first EDA notebook on the raw data `notebooks/00_raw_data_eda.ipynb` (Lesson 3), which loads the raw data, checks types, missing values and duplicates, and documents six data-quality issues. Still missing: the RMAL licence status and INE purchase prices for each parish, the yield calculation, the dashboard and the final recommendation.

## Known blockers or risks
- INE may publish sale prices per parish only for some periods, or hide them when there are few sales; secondary sources give different numbers.
- RMAL containment zones may not follow parish borders, which makes the licence filter less precise.
- Occupancy and revenue are model estimates; the real yield can be lower, so a sensitivity check is needed.
- Time: collecting two manual sources and building the dashboard has to fit into the remaining Module 7 lessons.

## Next steps
1. Collect the RMAL containment status for all 24 parishes into `data/external/rmal_zones.csv`, with source URL and date.
2. Collect INE median sale prices (€/m²) by parish into `data/external/ine_sale_price_m2.csv`.
3. Build the cleaning notebook and calculate the gross yield per parish with a sensitivity check (−20% occupancy, 30–40% costs).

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

0. `notebooks/00_raw_data_eda.ipynb` – first look at the raw data: types, missing values, duplicates, quality issues (optional, Lesson 3)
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
│  ├─ raw/          # original downloads, read-only (not in git); README + 300-row sample are in git
│  ├─ processed/    # cleaned analysis tables (not in git, rebuilt by notebooks)
│  └─ external/     # manually collected tables (RMAL zones, INE prices)
├─ notebooks/       # 00 (raw EDA) and 01–06, run in order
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
