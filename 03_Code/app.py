import streamlit as st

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