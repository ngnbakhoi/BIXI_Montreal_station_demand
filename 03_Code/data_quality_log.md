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
- 