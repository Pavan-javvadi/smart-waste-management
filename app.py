import streamlit as st
import pandas as pd
import pydeck as pdk

st.title("Smart Waste Management System")

# -------------------------
# Load datasets
# -------------------------
df = pd.read_csv("waste.csv")
cities = pd.read_csv("cities.csv")

# -------------------------
# Clean columns
# -------------------------
df.columns = df.columns.str.strip()
cities.columns = cities.columns.str.strip()

# -------------------------
# Convert numeric
# -------------------------
df["Waste Generated (Tons/Day)"] = pd.to_numeric(
    df["Waste Generated (Tons/Day)"], errors='coerce'
)

# -------------------------
# Merge datasets
# -------------------------
merged_df = pd.merge(df, cities, left_on="City/District", right_on="city")

# -------------------------
# Generate Alert
# -------------------------
def generate_alert(row):
    if row["Waste Generated (Tons/Day)"] > 8000:
        return "HIGH ALERT"
    elif row["Waste Generated (Tons/Day)"] > 5000:
        return "MEDIUM ALERT"
    else:
        return "LOW"

merged_df["Alert"] = merged_df.apply(generate_alert, axis=1)

# -------------------------
# Add Color
# -------------------------
def get_color(alert):
    if alert == "HIGH ALERT":
        return [255, 0, 0]
    elif alert == "MEDIUM ALERT":
        return [255, 165, 0]
    else:
        return [0, 255, 0]

merged_df["color"] = merged_df["Alert"].apply(get_color)

# -------------------------
# Filters
# -------------------------
st.subheader("🔍 Filters")

selected_city = st.multiselect(
    "Select City",
    merged_df["City/District"].unique(),
    default=merged_df["City/District"].unique()[:3]
)

selected_waste = st.multiselect(
    "Select Waste Type",
    merged_df["Waste Type"].unique(),
    default=merged_df["Waste Type"].unique()
)

# -------------------------
# Apply Filter
# -------------------------
filtered_df = merged_df[
    (merged_df["City/District"].isin(selected_city)) &
    (merged_df["Waste Type"].isin(selected_waste))
]

# -------------------------
# ✅ STEP 1: DOWNLOAD BUTTON
# -------------------------
st.subheader("⬇️ Download Data")

csv = filtered_df.to_csv(index=False).encode('utf-8')

st.download_button(
    label="Download CSV",
    data=csv,
    file_name="filtered_waste_data.csv",
    mime="text/csv"
)

# -------------------------
# KPI SECTION
# -------------------------
st.subheader("📊 Key Insights")

col1, col2, col3, col4 = st.columns(4)

total_waste = filtered_df["Waste Generated (Tons/Day)"].sum()
high_count = filtered_df[filtered_df["Alert"] == "HIGH ALERT"].shape[0]
medium_count = filtered_df[filtered_df["Alert"] == "MEDIUM ALERT"].shape[0]
low_count = filtered_df[filtered_df["Alert"] == "LOW"].shape[0]

col1.metric("Total Waste", f"{total_waste:.0f}")
col2.metric("High Alerts", high_count)
col3.metric("Medium Alerts", medium_count)
col4.metric("Low Alerts", low_count)

# -------------------------
# Data
# -------------------------
st.subheader("Data")
st.write(filtered_df)

# -------------------------
# Alerts Table
# -------------------------
st.subheader("Alerts")
st.write(filtered_df[[
    "City/District",
    "Waste Type",
    "Waste Generated (Tons/Day)",
    "Alert"
]])

# -------------------------
# Visualization
# -------------------------
st.subheader("Waste Visualization")
st.bar_chart(
    filtered_df.groupby("Waste Type")["Waste Generated (Tons/Day)"].sum()
)

# -------------------------
# MAP
# -------------------------
st.title("🗺️ Smart Waste Management Map")

map_data = filtered_df[[
    "City/District", "Alert", "lat", "lng", "color"
]].dropna()

map_data = map_data.rename(columns={
    "lat": "latitude",
    "lng": "longitude"
})

layer = pdk.Layer(
    "ScatterplotLayer",
    data=map_data,
    get_position='[longitude, latitude]',
    get_color="color",
    get_radius=50000,
    pickable=True
)

view_state = pdk.ViewState(
    latitude=20.5937,
    longitude=78.9629,
    zoom=4,
)

tooltip = {
    "html": "<b>City:</b> {City/District} <br/> <b>Alert:</b> {Alert}",
    "style": {"backgroundColor": "black", "color": "white"}
}

st.pydeck_chart(pdk.Deck(
    layers=[layer],
    initial_view_state=view_state,
    tooltip=tooltip
))
