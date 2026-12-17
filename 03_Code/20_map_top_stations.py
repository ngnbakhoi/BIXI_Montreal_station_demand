import duckdb
import folium

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

departures = con.execute("""
SELECT
    STARTSTATIONNAME,
    AVG(STARTSTATIONLATITUDE),
    AVG(STARTSTATIONLONGITUDE),
    COUNT(*)
FROM trips_raw
WHERE ENDSTATIONNAME IS NOT NULL
  AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY STARTSTATIONNAME
""").fetchall()

arrivals = con.execute("""
SELECT
    ENDSTATIONNAME,
    AVG(ENDSTATIONLATITUDE),
    AVG(ENDSTATIONLONGITUDE),
    COUNT(*)
FROM trips_raw
WHERE ENDSTATIONNAME IS NOT NULL
  AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY ENDSTATIONNAME
""").fetchall()

dep = {}
arr = {}
coords = {}

for name, lat, lon, n in departures:
    dep[name] = n
    coords[name] = (lat, lon)

for name, lat, lon, n in arrivals:
    arr[name] = n
    coords[name] = (lat, lon)

stations = []
for name in coords:
    net = arr.get(name, 0) - dep.get(name, 0)
    stations.append((name, net, coords[name][0], coords[name][1]))

stations.sort(key=lambda s: s[1])

drains = stations[:20]
gainers = stations[-20:]

m = folium.Map(location=[45.52, -73.58], zoom_start=13, tiles="OpenStreetMap")

max_abs = max(abs(s[1]) for s in drains + gainers)

for group, color in [(drains, "red"), (gainers, "blue")]:
    for name, net, lat, lon in group:
        folium.CircleMarker(
            location=[lat, lon],
            radius=4 + 14 * abs(net) / max_abs,
            color=color,
            fill=True,
            fill_opacity=0.6,
            tooltip=f"{name}: {net:+,}",
        ).add_to(m)

m.save("top_drains_gainers_map.html")
print("Map saved")

