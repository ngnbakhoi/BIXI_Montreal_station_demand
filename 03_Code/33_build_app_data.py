import os
import duckdb

DB = "/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb"
OUT = "/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/03_Code/data"

os.makedirs(OUT, exist_ok=True)
con = duckdb.connect(DB, read_only=True)


def save(name, query):
    path = f"{OUT}/{name}.parquet"
    con.execute(f"COPY ({query}) TO '{path}' (FORMAT PARQUET)")
    rows = con.execute(f"SELECT COUNT(*) FROM '{path}'").fetchone()[0]
    size_mb = os.path.getsize(path) / 1024 / 1024
    print(f"{name}: {rows} rows, {size_mb:.2f} MB")


# 1. Trips per day and hour (hourly chart)
save("hourly", """
    SELECT CAST(local_time AS DATE) AS day, hour(local_time) AS hour, COUNT(*) AS trips
    FROM (
        SELECT timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0)) AS local_time
        FROM trips_raw
        WHERE ENDSTATIONNAME IS NOT NULL AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
    )
    GROUP BY day, hour
    ORDER BY day, hour
""")

# 2. Trips per month and trip length in minutes (trip-length chart)
save("trip_length", """
    SELECT month(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0))) AS month,
           CAST((ENDTIMEMS - STARTTIMEMS) / 60000 AS INTEGER) AS minutes,
           COUNT(*) AS trips
    FROM trips_raw
    WHERE ENDSTATIONNAME IS NOT NULL AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
    GROUP BY month, minutes
    ORDER BY month, minutes
""")

# 3. Daily arrivals minus departures for every station (station explorer)
save("station_daily", """
    SELECT station, day, SUM(change) AS change
    FROM (
        SELECT STARTSTATIONNAME AS station,
               CAST(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0)) AS DATE) AS day,
               -1 AS change
        FROM trips_raw
        WHERE STARTSTATIONNAME IS NOT NULL AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
        UNION ALL
        SELECT ENDSTATIONNAME AS station,
               CAST(timezone('America/Montreal', to_timestamp(ENDTIMEMS / 1000.0)) AS DATE) AS day,
               1 AS change
        FROM trips_raw
        WHERE ENDSTATIONNAME IS NOT NULL AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
    )
    WHERE day >= DATE '2025-01-01' AND day < DATE '2026-01-01'
    GROUP BY station, day
    ORDER BY station, day
""")

con.close()