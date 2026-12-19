import duckdb
from datetime import datetime, timezone

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

def fmt(ms):
    return datetime.fromtimestamp(ms / 1000, tz=timezone.utc).strftime("%Y-%m-%d")

names = [
    "Laurier / St-Denis",
    "Berri / Cherrier",
    "Métro Mont-Royal (Utilités publiques / Rivard)",
    "Métro Sherbrooke (de Rigaud / Berri)",
    "Parc Jeanne-Mance (monument sir George-Étienne-Cartier)",
    "du Mont-Royal / Clark",
    "Métro St-Laurent (de Maisonneuve / St-Laurent)",
    "de la Commune / Place Jacques-Cartier",
    "Square-Victoria (Viger / du Square-Victoria)",
    "Complexe Desjardins (St-Urbain / René-Lévesque)",
]

for name in names:
    first_ms, last_ms = con.execute("""
        SELECT MIN(STARTTIMEMS), MAX(STARTTIMEMS)
        FROM trips_raw
        WHERE STARTSTATIONNAME = ?
    """, [name]).fetchone()
    print(name, "|", fmt(first_ms), "to", fmt(last_ms))

cutoff_ms = int(datetime(2025, 11, 12, tzinfo=timezone.utc).timestamp() * 1000)

total, early = con.execute("""
    SELECT COUNT(*), SUM(CASE WHEN last_ms < ? THEN 1 ELSE 0 END)
    FROM (
        SELECT STARTSTATIONNAME, MAX(STARTTIMEMS) AS last_ms
        FROM trips_raw
        GROUP BY STARTSTATIONNAME
    )
""", [cutoff_ms]).fetchone()

print("\nStations with trips:", total)
print("Stations whose last trip is before Nov 12, 2025:", early)
