# Project brief

**Decision-maker:** A private investor (individual, not a company) with a budget of up to €400,000 who plans to buy one 1-bedroom apartment (T1) in the municipality of Lisbon and run it as a short-term rental (Alojamento Local, AL).

**Decision to be made:** In which of Lisbon's 24 parishes (freguesias) to buy the apartment, or, if no parish where a new AL licence is possible reaches the target yield, to buy for medium/long-term rental instead.

**Why the decision matters now:** Lisbon's amended Local Lodging Regulation (RMAL) has been in force since 6 Dec 2025: in absolute containment areas no new AL registrations are allowed, in relative containment areas only by exception. At the same time purchase prices are at record levels (Lisbon median sale price €4,875/m² in 2025, INE via idealista). Buying in the wrong parish can make the business plan impossible.

**What could happen if no action is taken:** The investor buys on intuition (e.g. in the historic centre), cannot get a new AL licence or pays a premium price, and earns a gross yield below a low-risk alternative. €400k of capital would be locked in an under-performing asset.

**Project deadline:** End of Module 7 — final capstone presentation (exact date: see LMS schedule). Data collection finished within 2 weeks of this kickoff.

**One-sentence project brief:** Rank Lisbon's 24 parishes by expected gross short-term-rental yield for a 1-bedroom apartment, keep only parishes where a new AL licence can legally be obtained, and recommend 1–3 parishes (or long-term rental) to the investor.

## Business → data questions

| Business question | Data question | Metric |
|---|---|---|
| 1. Where am I allowed to run a short-term rental? | For each of the 24 parishes: is a new AL registration allowed, allowed only by exception, or not allowed under the RMAL in force? | Licence status per parish (free / relative containment / absolute containment); count of parishes in each group |
| 2. How much will guests pay per night? | What is the median nightly price of entire-home 1-bedroom listings in each parish? | Median and IQR of €/night per parish vs city median (€134 for 1-bed entire homes in the Inside Airbnb Lisbon snapshot of 19 Sep 2026) |
| 3. How often will the apartment be booked? | What is the median estimated number of booked nights per year for 1-bed entire homes in each parish? | Median estimated occupancy (nights / 365) per parish vs city median (78 nights) |
| 4. Is the rent worth the purchase price? | What is the expected gross yield = median annual STR revenue ÷ (median sale price €/m² × 55 m²) in each parish? | Gross yield % per parish, ranked; compared with a 5% target and with long-term rent yield |
| 5. How strong is the competition? | How many active 1-bed entire-home listings are there per parish, and what share belongs to professional hosts (2+ listings)? | Listing count and % professional hosts per parish; listings per 1,000 dwellings (Census 2021) |

## Success criteria

| Criterion | Target | Check |
|---|---|---|
| Coverage of relevant entities | 24 of 24 Lisbon parishes in the final ranking table; ≥ 95% of 1-bed entire-home listings from the snapshot kept after cleaning (5,983 listings in the raw snapshot) | Row counts before/after cleaning printed in the notebook; parish count = 24 |
| Completeness of key variables | Price and estimated revenue present for ≥ 90% of 1-bed listings (91% today); sale price €/m² for ≥ 20 of 24 parishes; licence status for 24 of 24 | Missing-value report per column (df.isna().mean()) saved to reports/ |
| Geographic / segment coverage | Every parish ranked; parishes with < 30 one-bed listings (4 of 24 today) flagged as 'low sample' and not recommended | Count table per parish; flag column in final table |
| Recommendation clarity | Final recommendation names 1–3 parishes, their licence status, expected gross yield range and one fallback option, on one slide | A non-analyst reads the slide and can repeat the decision in one sentence |
| Presentation quality | ≤ 10 slides, ≤ 10 minutes; every chart title states the message; notebook runs end-to-end (Restart & Run All) without errors | Timed rehearsal; Restart & Run All before submission; peer feedback |

## Initial hypothesis

**Initial hypothesis:** The best gross short-term-rental yield for a 1-bedroom apartment is not in the historic centre (Santa Maria Maior, Misericórdia), where demand is highest but purchase prices are high and new AL licences are restricted, but in a parish just outside the centre with medium prices and solid demand (candidates to test: Arroios, Penha de França, Ajuda, Alcântara).

**Evidence that would support it:** In at least one licensable candidate parish the gross yield is ≥ 5% and ≥ the centre's yield, with median occupancy ≥ 60 nights/year and ≥ 30 comparable listings (first look at the snapshot, entire homes of all sizes: Ajuda ~84 nights and ~€12.9k median revenue per year vs ~108 nights and ~€19.3k in Santa Maria Maior).

**Evidence that would refute it:** Centre parishes still have the highest yield after dividing by purchase price; or all candidate parishes are in absolute containment; or no licensable parish reaches 5% gross yield.

**Possible recommendation:** Buy a 1-bedroom apartment (≤ €400k, ~55 m²) in the top-ranked licensable parish, target gross yield ≥ 5%; if no licensable parish reaches the target, buy for medium/long-term rental in the parish with the best price-to-rent ratio.

**Main risk / caveat:** Occupancy and revenue are Inside Airbnb estimates from one snapshot (not real bookings); yield is gross (no taxes, fees, cleaning, condominium); RMAL zones can change every 2 years; assumed apartment size (55 m²) and budget are assumptions to confirm with the investor.

## 60-second pitch

We are helping a private investor with a €400k budget decide in which Lisbon parish to buy a 1-bedroom apartment for short-term rental. We will use Inside Airbnb listings, INE sale prices by parish and Lisbon's AL containment rules to compare nightly price, occupancy, gross yield, competition and licence status across all 24 parishes. The project will be successful when every parish is ranked, key variables are ≥ 90% complete and the investor gets 1–3 named parishes with an expected yield range on one slide. Our initial hypothesis is that a licensable parish just outside the historic centre beats the centre on yield, but we will test it against the risk that occupancy estimates are too optimistic and that the licence rules block the candidates.
