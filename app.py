import streamlit as st
import pandas as pd

st.title("Smart Waste Management System")

df = pd.read_csv("waste.csv")

df.columns = df.columns.str.strip()

df["Waste Generated (Tons/Day)"] = pd.to_numeric(df["Waste Generated (Tons/Day)"], errors='coerce')

def generate_alert(row):
    if row["Waste Generated (Tons/Day)"] > 8000:
        return "HIGH ALERT"
    elif row["Waste Generated (Tons/Day)"] > 5000:
        return "MEDIUM ALERT"
    else:
        return "LOW"

df["Alert"] = df.apply(generate_alert, axis=1)

st.subheader("Data")
st.write(df.head())

st.subheader("Alerts")
st.write(df[["City/District", "Waste Type", "Waste Generated (Tons/Day)", "Alert"]].head())

st.subheader("Visualization")
st.bar_chart(df.groupby("Waste Type")["Waste Generated (Tons/Day)"].sum())