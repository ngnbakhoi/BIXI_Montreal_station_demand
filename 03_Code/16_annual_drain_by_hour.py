import duckdb

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

stations = [
    "Métro Mont-Royal (Utilités publiques / Rivard)",
    "Laurier / St-Denis",
]

for station in stations:
    print("\n" + station)
    print("hour | arrivals | departures | net")

    rows = con.execute("""
    WITH clean AS (
        SELECT *
        FROM trips_raw
        WHERE ENDSTATIONNAME IS NOT NULL
          AND (ENDTIMEMS - STARTTIMEMS) <= 24 * 3600 * 1000
    ),
    departures AS (
        SELECT EXTRACT(hour FROM timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0))) AS hr,
               COUNT(*) AS n
        FROM clean
        WHERE STARTSTATIONNAME = ?
        GROUP BY hr
    ),
    arrivals AS (
        SELECT EXTRACT(hour FROM timezone('America/Montreal', to_timestamp(ENDTIMEMS / 1000.0))) AS hr,
               COUNT(*) AS n
        FROM clean
        WHERE ENDSTATIONNAME = ?
        GROUP BY hr
    )
    SELECT COALESCE(a.hr, d.hr) AS hr,
           COALESCE(a.n, 0) AS arrivals,
           COALESCE(d.n, 0) AS departures,
           COALESCE(a.n, 0) - COALESCE(d.n, 0) AS net
    FROM arrivals a
    FULL OUTER JOIN departures d ON a.hr = d.hr
    ORDER BY hr
    """, [station, station]).fetchall()

    for row in rows:
        print(row)

    print("Total net:", sum(r[3] for r in rows))

con.close()