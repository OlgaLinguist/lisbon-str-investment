# Data dictionary — `data/processed/listings_1bed_lisbon.csv`

One row = one Airbnb listing (entire home/apt, 1 bedroom, municipality of Lisbon). Source snapshot: Inside Airbnb, 19 Sep 2026. Last update: 20 Dec 2026.

| Column | Type | Source | Description | Unit / values | Missing rule | Example |
|---|---|---|---|---|---|---|
| listing_id | integer | Inside Airbnb `id` | Unique listing ID | — | never missing; duplicates removed (0 found) | 6499 |
| parish | text | Inside Airbnb `neighbourhood_cleansed`, accents restored | Lisbon parish (freguesia) | 24 official names | never missing | Belém |
| price_night_eur | float | Inside Airbnb `price` | Asking price per night | € | 8.9% missing → excluded from price/revenue stats, not set to 0 | 89.00 |
| est_occupancy_nights | integer | Inside Airbnb `estimated_occupancy_l365d` | Estimated booked nights, last 12 months | nights, 0–365 | never missing; 0 = no estimated bookings (not missing) | 156 |
| est_revenue_year_eur | float | Inside Airbnb `estimated_revenue_l365d` | Estimated revenue, last 12 months | € / year | 8.9% missing (same rows as price) | 13884 |
| reviews_per_month | float | Inside Airbnb | Reviews per month (demand proxy) | ≥ 0 | missing = no reviews → set to 0 | 0.84 |
| host_listings_count | integer | Inside Airbnb `calculated_host_listings_count` | Listings of the same host in this snapshot | ≥ 1 | never missing | 1 |
| professional_host | boolean | derived: host_listings_count > 1 | Host runs 2+ listings | True / False | never missing | False |
| review_score | float | Inside Airbnb `review_scores_rating` | Average guest rating | 0–5 | 7.8% missing = no reviews yet | 4.52 |
| has_licence_number | boolean | derived from `license` | Listing shows an AL registration number | True / False | missing or "Exempt" → False | False |
| room_type, bedrooms, accommodates, snapshot_date | text / int / int / date | Inside Airbnb | Filters and context | — | never missing | Entire home/apt, 1, 3, 2026-09-20 |

Planned parish-level fields (from `data/external/`): `al_zone_status` (absolute / relative / none), `sale_price_eur_m2` (€/m²).
