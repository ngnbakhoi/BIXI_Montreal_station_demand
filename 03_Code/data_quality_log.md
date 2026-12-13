# Data Quality Log

## 2026-12-09

### Source file
- BIXI 2025 open data CSV: `DonneesOuvertes2025_010203040506070809101112 copy.csv`
- Size: 2,796,666,808 bytes (2.8 GB)
- Stored unchanged in `01_Raw_Data`. Not opened in Excel or Numbers.
- Loaded into DuckDB as `trips_raw`.

### Row counts
| Measure | Value |
|---|---|
| Rows in `trips_raw` | 14,249,363 |
| Trips with a missing end station | 51,823 (0.36% of raw rows) |
| Trips lasting over 24 hours | 4,031 (about 0.03% of raw rows) |
| Rows in `trips_clean` | 14,193,509 (99.6% of raw rows) |
| Distinct start stations | 1,295 |

### Date coverage
- First trip: 2025-01-01 00:05:26
- Last trip: 2025-12-31 23:57:01
- Times converted from UTC to America/Montreal.

### Cleaning rules
View `trips_clean` keeps a trip only if:
- It has an end station name.
- Its duration is 24 hours or less.

The raw table `trips_raw` is not changed.

### Findings
- The blank destination fields seen earlier affect only about 0.36% of trips. The file is not incomplete as a whole.
- The first and last dates span the full calendar year.

### Limitations
- Monthly completeness is not yet checked. Gaps inside the year are still possible.
- Station names are used as identifiers. Duplicate or renamed stations have not been checked.
- Trip records show completed journeys only. They do not prove a shortage or a full station.

### Open items
- Check trips per month for gaps or unusually thin months.
- Check for duplicate or renamed station names.
- Confirm whether the copy of the CSV in Downloads was deleted.

### Monthly completeness check (trips_clean, Montréal time)
- All 12 months of 2025 are present, and every calendar day has trips.
- Monthly trips sum to 14,193,509, matching the trips_clean row count.
- Volume is seasonal: peak 2,321,461 (July); winter lows 43,707 (February) and 99,136 (December).
- April to November hold about 97.6% of annual trips, so annual rankings mainly reflect the riding season.
- Low winter counts look like reduced service, not missing data. Not confirmed with BIXI.

### Station name check: Union / Ste-Catherine
- "Ste-Catherine / Union": 31,483 starts and 28,964 ends, active 2025-01-01 to 2025-12-31.
- "Union / Ste-Catherine": 20,907 starts and 22,117 ends, active 2025-03-26 to 2025-12-01.
- Both names are active over the same dates, so this is not a simple rename.
- Location check (trips_raw): both names have fixed coordinates.
    + Ste-Catherine / Union: 45.503704, -73.569415 
    + Union / Ste-Catherine: 45.504027, -73.569702
- The two locations are about 42.3 m apart, both in Ville-Marie.
- Conclusion: two separate stations on neighbouring corners. Not merged.