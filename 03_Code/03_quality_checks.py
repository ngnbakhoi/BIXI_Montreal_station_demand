import duckdb

db_path = "/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb"
con = duckdb.connect(db_path, read_only=True)

checks = {
    "1. Missing start station": """
        SELECT COUNT(*) AS missing_start_name
        FROM trips_raw
        WHERE STARTSTATIONNAME IS NULL
    """,
    "2. Trip duration (minutes)": """
        SELECT
            MIN((ENDTIMEMS - STARTTIMEMS) / 60000.0) AS shortest,
            MAX((ENDTIMEMS - STARTTIMEMS) / 60000.0) AS longest,
            SUM(CASE WHEN ENDTIMEMS <= STARTTIMEMS THEN 1 ELSE 0 END) AS zero_or_negative,
            SUM(CASE WHEN (ENDTIMEMS - STARTTIMEMS) > 86400000 THEN 1 ELSE 0 END) AS over_24h
        FROM trips_raw
        WHERE ENDTIMEMS IS NOT NULL
    """,
    "3. Missing end by month (local time)": """
        SELECT
            strftime((epoch_ms(STARTTIMEMS) AT TIME ZONE 'UTC') AT TIME ZONE 'America/Montreal', '%Y-%m') AS month,
            COUNT(*) AS trips,
            SUM(CASE WHEN ENDSTATIONNAME IS NULL THEN 1 ELSE 0 END) AS missing_end
        FROM trips_raw
        GROUP BY month
        ORDER BY month
    """,
    "4. Duplicate trips": """
        SELECT COUNT(*) AS duplicate_groups
        FROM (
            SELECT STARTTIMEMS, STARTSTATIONNAME, ENDTIMEMS, ENDSTATIONNAME
            FROM trips_raw
            GROUP BY ALL
            HAVING COUNT(*) > 1
        )
    """,
}

for label, sql in checks.items():
    print("\n" + label)
    print(con.execute(sql).df().to_string(index=False))

con.close()