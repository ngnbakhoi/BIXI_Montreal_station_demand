import streamlit as st
import duckdb
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="BIXI Montréal 2025", layout="wide")

st.title("BIXI Montréal 2025")
st.write("How Montréalers ride BIXI, and where the bike network gets out of balance.")

col1, col2, col3 = st.columns(3)
col1.metric("Trips in 2025", "14.2 million")
col2.metric("Median trip", "11 min")
col3.metric("Stations that lose bikes", "44.8%")

st.header("1. Overview")
st.image("overview_monthly_trips.png")

st.header("2. Rider tendencies")

left, right = st.columns(2)
with left:
    st.subheader("Trips by hour")
    st.image("hourly_profile.png")
    st.write("Weekday peaks come at 8 am and 5 pm. Weekend trips peak around 4 pm.")
with right:
    st.subheader("Trip length")
    st.image("trip_length.png")
    st.write("45.0% of trips are under 10 minutes.")

st.subheader("Top routes")
st.image("top_flows.png")
st.write("Morning routes run to métro stations and evening routes run back.")

st.subheader("Trips between boroughs")
st.image("borough_flows.png")
st.write("46.9% of trips cross a borough line.")

st.header("3. The problem: drains and gainers")

left, right = st.columns(2)
with left:
    st.subheader("One drain and one gainer")
    st.image("cumulative_net.png")
    st.write("Laurier / St-Denis loses 20,923 bikes in the year. Métro St-Laurent gains 27,030.")
with right:
    st.subheader("Share of drains")
    st.image("share_of_drains.png")
    st.write("583 of 1,302 stations (44.8%) lose bikes. 714 (54.8%) gain bikes.")

DB = "/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb"


@st.cache_data
def get_stations():
    con = duckdb.connect(DB, read_only=True)
    rows = con.execute("""
        SELECT DISTINCT STARTSTATIONNAME FROM trips_raw
        WHERE STARTSTATIONNAME IS NOT NULL ORDER BY 1
    """).fetchall()
    con.close()
    return [r[0] for r in rows]


@st.cache_data
def get_daily_change(station):
    con = duckdb.connect(DB, read_only=True)
    df = con.execute("""
        SELECT day, SUM(change) AS change FROM (
            SELECT CAST(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0)) AS DATE) AS day,
                   -1 AS change
            FROM trips_raw
            WHERE STARTSTATIONNAME = ? AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
            UNION ALL
            SELECT CAST(timezone('America/Montreal', to_timestamp(ENDTIMEMS / 1000.0)) AS DATE) AS day,
                   1 AS change
            FROM trips_raw
            WHERE ENDSTATIONNAME = ? AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
        )
        WHERE day >= DATE '2025-01-01' AND day < DATE '2026-01-01'
        GROUP BY day ORDER BY day
    """, [station, station]).df()
    con.close()
    return df


st.header("4. Explore a station")

stations = get_stations()
default = stations.index("Laurier / St-Denis") if "Laurier / St-Denis" in stations else 0
station = st.selectbox("Choose a station", stations, index=default)

df = get_daily_change(station)
df["cumulative"] = df["change"].cumsum()

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(pd.to_datetime(df["day"]), df["cumulative"], color="steelblue")
ax.axhline(0, color="gray", linewidth=1)
ax.set_title(f"{station}: cumulative net bikes, 2025")
ax.set_ylabel("Arrivals minus departures")
st.pyplot(fig)

final = int(df["cumulative"].iloc[-1])
st.metric("Net change over 2025", f"{final:+,}")