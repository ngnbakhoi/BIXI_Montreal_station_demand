import duckdb
from datetime import datetime, timezone

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

name = "Métro Mont-Royal (Utilités publiques / Rivard)"

rows = con.execute("""
SELECT
    MIN(STARTTIMEMS),
    MAX(STARTTIMEMS),
    COUNT(*)
FROM trips_raw
WHERE STARTSTATIONNAME = ?
""", [name]).fetchone()

first_ms, last_ms, n = rows

print("Trips starting at Mont-Royal:", n)
print("First trip:", datetime.fromtimestamp(first_ms / 1000, tz=timezone.utc))
print("Last trip:", datetime.fromtimestamp(last_ms / 1000, tz=timezone.utc))

overall = con.execute("""
SELECT MAX(STARTTIMEMS) FROM trips_raw
""").fetchone()[0]

print("Last trip in the whole dataset:", datetime.fromtimestamp(overall / 1000, tz=timezone.utc))