import textwrap
import duckdb
import matplotlib.pyplot as plt

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

windows = {"Morning (6-9 am)": (6, 9), "Evening (4-7 pm)": (16, 19)}
TOP_N = 10


def wrap(name):
    return "\n".join(textwrap.wrap(name, 28))


fig, axes = plt.subplots(2, 1, figsize=(11, 18))

for ax, (title, (h0, h1)) in zip(axes, windows.items()):
    rows = con.execute(f"""
    SELECT STARTSTATIONNAME AS start_stn, ENDSTATIONNAME AS end_stn, COUNT(*) AS trips
    FROM (
        SELECT STARTSTATIONNAME, ENDSTATIONNAME,
               timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0)) AS local_time
        FROM trips_raw
        WHERE ENDSTATIONNAME IS NOT NULL
          AND STARTSTATIONNAME IS NOT NULL
          AND STARTSTATIONNAME <> ENDSTATIONNAME
          AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
    )
    WHERE dayofweek(local_time) BETWEEN 1 AND 5
      AND hour(local_time) >= {h0} AND hour(local_time) < {h1}
    GROUP BY start_stn, end_stn
    ORDER BY trips DESC
    LIMIT {TOP_N}
    """).fetchall()

    print(title)
    for s, e, n in rows:
        print(f"{n:>7,}  {s} -> {e}")
    print()

    labels = [f"{wrap(s)}\n→ {wrap(e)}" for s, e, n in rows][::-1]
    values = [n for s, e, n in rows][::-1]
    bars = ax.barh(labels, values, color="steelblue")
    ax.bar_label(bars, labels=[f"{v:,}" for v in values], padding=3)
    ax.margins(x=0.12)
    ax.tick_params(axis="y", labelsize=12)
    ax.set_title(f"Top routes, weekdays: {title}")
    ax.set_xlabel("Trips")

plt.tight_layout()
plt.savefig("top_flows.png", dpi=150)