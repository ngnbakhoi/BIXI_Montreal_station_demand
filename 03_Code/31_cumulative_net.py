import duckdb
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

def cumulative(station):
    return con.execute("""
    WITH moves AS (
        SELECT CAST(timezone('America/Montreal', to_timestamp(ENDTIMEMS / 1000.0)) AS DATE) AS day, 1 AS delta
        FROM trips_raw
        WHERE ENDSTATIONNAME = $s AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
        UNION ALL
        SELECT CAST(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0)) AS DATE), -1
        FROM trips_raw
        WHERE STARTSTATIONNAME = $s AND ENDSTATIONNAME IS NOT NULL
          AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
    )
    SELECT day, SUM(SUM(delta)) OVER (ORDER BY day) AS cum_net
    FROM moves GROUP BY day ORDER BY day
    """, {"s": station}).fetchall()

drain = cumulative("Laurier / St-Denis")
gainer = cumulative("Métro St-Laurent (de Maisonneuve / St-Laurent)")
print("Drain final:", drain[-1][1])
print("Gainer final:", gainer[-1][1])

plt.figure(figsize=(11, 5))
plt.plot([r[0] for r in drain], [r[1] for r in drain], color="firebrick", label="Laurier / St-Denis (drain)")
plt.plot([r[0] for r in gainer], [r[1] for r in gainer], color="seagreen", label="Métro St-Laurent (gainer)")
plt.axhline(0, color="gray", linewidth=0.8)
plt.title("Cumulative net bikes, 2025: one drain and one gainer")
plt.xlabel("Month (2025)")
plt.ylabel("Cumulative net bikes (arrivals minus departures)")
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%b"))
plt.gca().xaxis.set_major_locator(mdates.MonthLocator())
plt.legend(loc="upper left")
plt.tight_layout()
plt.savefig("cumulative_net.png", dpi=150)