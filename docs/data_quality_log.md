# Data quality log

Latest update: 20 Dec 2026 (Inside Airbnb snapshot 19 Sep 2026).

- **Duplicates:** checked on `listing_id` — 0 duplicates.
- **Filters:** 25,020 raw rows (Lisbon metro area) → 17,153 municipality of Lisbon → 12,878 entire home/apt → 5,983 with 1 bedroom.
- **Conversions:** `price` text ("$1,234.00") → float €; parish names: 8 names had lost accents (e.g. "Misericrdia" → "Misericórdia").
- **Derived variables:** `professional_host` (host_listings_count > 1), `has_licence_number` (licence present and not "Exempt").
- **Zero vs missing:** `est_occupancy_nights = 0` means no estimated bookings; missing `price` / `revenue` (8.9%) means no price quote — kept as missing, never 0. Missing `reviews_per_month` = 0 reviews.
- **Personal data:** host names, URLs and pictures are never written to processed files.
- **Coverage gaps / limitations:** occupancy and revenue are Inside Airbnb estimates based on reviews, not real bookings; one snapshot only; 4 parishes have < 30 listings (Benfica, Carnide, Santa Clara, São Domingos de Benfica).
