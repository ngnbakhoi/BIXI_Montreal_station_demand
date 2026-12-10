import duckdb

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

con.execute("""
CREATE OR REPLACE VIEW trips_clean AS
SELECT
    STARTSTATIONNAME AS start_station,
    ENDSTATIONNAME AS end_station,
    (epoch_ms(STARTTIMEMS) AT TIME ZONE 'UTC') AT TIME ZONE 'America/Montreal' AS start_local,
    (epoch_ms(ENDTIMEMS) AT TIME ZONE 'UTC') AT TIME ZONE 'America/Montreal' AS end_local
FROM trips_raw
WHERE ENDSTATIONNAME IS NOT NULL
  AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
""")

print(con.execute("SELECT COUNT(*) FROM trips_clean").fetchone())
con.close()