from pathlib import Path

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

DATA = Path(__file__).parent / "data"

HERE = Path(__file__).parent

MONTHS = ["January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]


@st.cache_data
def get_hourly(month):
    df = pd.read_parquet(DATA / "hourly.parquet")
    df["day"] = pd.to_datetime(df["day"])
    if month != 0:
        df = df[df["day"].dt.month == month]

    is_weekend = df["day"].dt.weekday >= 5
    weekday_avg = average_per_hour(df[~is_weekend])
    weekend_avg = average_per_hour(df[is_weekend])
    return weekday_avg, weekend_avg


def average_per_hour(data):
    days = data["day"].nunique()
    per_hour = data.groupby("hour")["trips"].sum().reindex(range(24), fill_value=0)
    return (per_hour / days).tolist()


@st.cache_data
def get_trip_length(month):
    df = pd.read_parquet(DATA / "trip_length.parquet")
    if month != 0:
        df = df[df["month"] == month]
    df = df.groupby("minutes")["trips"].sum().reset_index().sort_values("minutes")
    rows = [(int(m), int(t)) for m, t in zip(df["minutes"], df["trips"])]

    total = sum(trips for minutes, trips in rows)
    running = 0
    median = 0
    for minutes, trips in rows:
        running += trips
        if running >= total / 2:
            median = minutes
            break
    under_10 = sum(trips for minutes, trips in rows if minutes < 10)
    pct_under_10 = round(100 * under_10 / total, 1)
    return rows, median, pct_under_10


st.set_page_config(page_title="BIXI Montréal 2025", layout="wide")

st.title("BIXI Montréal 2025")
st.write("How Montréalers ride BIXI, and where the bike network gets out of balance.")
st.sidebar.header("Filters")
month_name = st.sidebar.selectbox("Month", ["All months"] + MONTHS)
month = 0 if month_name == "All months" else MONTHS.index(month_name) + 1
st.sidebar.write("The month filter applies to the hourly and trip-length charts.")

col1, col2, col3 = st.columns(3)
col1.metric("Trips in 2025", "14.2 million")
col2.metric("Median trip", "11 min")
col3.metric("Stations that lose bikes", "44.8%")

st.header("1. Overview")
st.image(str(HERE / "overview_monthly_trips.png"))

st.header("2. Rider tendencies")

left, right = st.columns(2)
with left:
    st.subheader("Trips by hour")
    weekday_avg, weekend_avg = get_hourly(month)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(range(24), weekday_avg, label="Weekday", color="steelblue", marker="o")
    ax.plot(range(24), weekend_avg, label="Weekend", color="orange", marker="o")
    ax.set_xlabel("Hour of day")
    ax.set_ylabel("Average trips per hour")
    ax.set_xticks(range(0, 24, 2))
    ax.legend()
    st.pyplot(fig)

    wd_peak = weekday_avg.index(max(weekday_avg))
    we_peak = weekend_avg.index(max(weekend_avg))
    st.write(f"Weekday trips peak at {wd_peak}:00. Weekend trips peak at {we_peak}:00.")
with right:
    st.subheader("Trip length")
    rows, median, pct_under_10 = get_trip_length(month)
    chart_rows = [(m, t) for m, t in rows if m < 60]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar([m for m, t in chart_rows], [t / 1000 for m, t in chart_rows], color="steelblue")
    ax.axvline(median, color="red", linestyle="--", label=f"Median: {median} min")
    ax.set_xlabel("Trip length (minutes)")
    ax.set_ylabel("Trips (thousands)")
    ax.legend()
    st.pyplot(fig)

    st.write(f"Median trip is {median} minutes. {pct_under_10}% of trips are under 10 minutes.")

st.subheader("Top routes")
st.image(str(HERE / "top_flows.png"))
st.write("Morning routes run to métro stations and evening routes run back.")

st.subheader("Trips between boroughs")
st.image(str(HERE / "borough_flows.png"))
st.write("46.9% of trips cross a borough line.")

st.header("3. The problem: drains and gainers")

left, right = st.columns(2)
with left:
    st.subheader("One drain and one gainer")
    st.image(str(HERE / "cumulative_net.png"))
    st.write("Laurier / St-Denis loses 20,923 bikes in the year. Métro St-Laurent gains 27,030.")
with right:
    st.subheader("Share of drains")
    st.image(str(HERE / "share_of_drains.png"))
    st.write("583 of 1,302 stations (44.8%) lose bikes. 714 (54.8%) gain bikes.")

@st.cache_data
def get_stations():
    df = pd.read_parquet(DATA / "station_daily.parquet")
    return sorted(df["station"].unique())


@st.cache_data
def get_daily_change(station):
    df = pd.read_parquet(DATA / "station_daily.parquet")
    df = df[df["station"] == station][["day", "change"]]
    return df.sort_values("day").reset_index(drop=True)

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