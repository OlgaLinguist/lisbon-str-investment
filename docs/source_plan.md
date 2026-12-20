# Source plan

| Source | Fields expected | Access method | Risk / limitation |
|---|---|---|---|
| Inside Airbnb – Lisbon listings.csv.gz (snapshot 19 Sep 2026) | id, parish, room_type, bedrooms, price, estimated occupancy & revenue, host listings, licence, reviews | Direct CSV download from insideairbnb.com/get-the-data | Occupancy and revenue are model estimates based on reviews; price is an asking price; one snapshot only; accents lost in parish names (e.g. 'Misericrdia') → mapping table needed |
| INE (Statistics Portugal) – median value of dwelling sales, €/m², by parish | parish, period, €/m² | Download from ine.pt / statistics portal (XLSX/CSV) or INE press release tables | Parish level may exist only for some periods or be suppressed for small samples; sales not asking prices; figures in secondary media differ → use INE only |
| Câmara Municipal de Lisboa – RMAL (2nd amendment, in force 6 Dec 2025) | parish / area, containment type, effective date | Manual extraction from the official regulation text and municipal website | Zones may not follow parish borders; reviewed every 2 years and monitored monthly; exceptions possible → record date checked |
| INE – Census 2021, dwellings by parish | parish, number of dwellings | Download from ine.pt / censos2021 | Data from 2021; used only for a density ratio |

## Data ethics and quality

- Only public sources.
- No personal data used: host names, host URLs and pictures are dropped at load time; only listing-level aggregates are reported.
- Collection date and URL recorded for every file in data/raw/.
- Missing values and coverage gaps documented in reports/.
- Raw files are never edited; all cleaning in notebooks.
