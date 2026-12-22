import streamlit as st

st.set_page_config(page_title="BIXI Montréal 2025", layout="wide")
st.title("BIXI Montréal 2025")

st.header("1. Overview")
st.image("overview_monthly_trips.png")

st.header("2. Rider tendencies")

st.subheader("Trips by hour")
st.image("hourly_profile.png")  # CHANGE to your hourly profile file name
st.write("Weekday peaks come at 8 am and 5 pm. Weekend trips peak around 4 pm.")

st.subheader("Trip length")
st.image("trip_length.png")
st.write("Median trip is 11 minutes. 45.0% of trips are under 10 minutes.")

st.subheader("Top routes, weekday mornings and evenings")
st.image("top_flows.png")
st.write("Morning routes run to métro stations and evening routes run back.")

st.subheader("Trips between boroughs")
st.image("borough_flows.png")
st.write("46.9% of trips cross a borough line.")

st.header("3. The problem: drains and gainers")

st.subheader("One drain and one gainer, cumulative")
st.image("cumulative_net.png")
st.write("Laurier / St-Denis loses 20,923 bikes in the year. Métro St-Laurent gains 27,030.")

st.subheader("Share of drains")
st.image("share_of_drains.png")
st.write("583 of 1,302 stations (44.8%) lose bikes. 714 (54.8%) gain bikes.")