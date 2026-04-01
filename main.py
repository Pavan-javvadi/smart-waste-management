import pandas as pd

# Load dataset
df = pd.read_csv("waste.csv")

# Show first rows
print("Original Data:\n")
print(df.head())

# -------------------------------
# Step 3.1: Clean column names
# -------------------------------
df.columns = df.columns.str.strip()

# -------------------------------
# Step 3.2: Convert important columns to numeric
# -------------------------------
df["Waste Generated (Tons/Day)"] = pd.to_numeric(df["Waste Generated (Tons/Day)"], errors='coerce')

df["Recycling Rate (%)"] = pd.to_numeric(df["Recycling Rate (%)"], errors='coerce')

df["Population Density (People/km²)"] = pd.to_numeric(df["Population Density (People/km²)"], errors='coerce')

# -------------------------------
# Step 3.3: Remove missing values
# -------------------------------
df = df.dropna()

# -------------------------------
# Step 3.4: Check cleaned data
# -------------------------------
print("\nCleaned Data Info:\n")
print(df.info())

print("\nCleaned Data Sample:\n")
print(df.head())
# -------------------------------
# STEP 4: Smart Alerts
# -------------------------------

def generate_alert(row):
    if row["Waste Generated (Tons/Day)"] > 8000:
        return "🔴 HIGH ALERT"
    elif row["Waste Generated (Tons/Day)"] > 5000:
        return "🟠 MEDIUM ALERT"
    else:
        return "🟢 LOW"

# apply function
df["Alert"] = df.apply(generate_alert, axis=1)

# show result
print("\nAlerts Data:\n")
print(df[["City/District", "Waste Type", "Waste Generated (Tons/Day)", "Alert"]].head())
# -------------------------------
# STEP 5: Route Optimization (Simple)
# -------------------------------

# Priority assign
def priority(alert):
    if "HIGH" in alert:
        return 1
    elif "MEDIUM" in alert:
        return 2
    else:
        return 3

df["Priority"] = df["Alert"].apply(priority)

# Sort based on priority
route_df = df.sort_values(by="Priority")

print("\nOptimized Collection Route:\n")
print(route_df[["City/District", "Waste Type", "Waste Generated (Tons/Day)", "Alert", "Priority"]].head(10))
import matplotlib.pyplot as plt

# -------------------------------
# STEP 6: Visualization
# -------------------------------

# Waste by type
waste_by_type = df.groupby("Waste Type")["Waste Generated (Tons/Day)"].sum()

plt.figure()
waste_by_type.plot(kind="bar")

plt.title("Waste Generation by Type")
plt.xlabel("Waste Type")
plt.ylabel("Waste Generated")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()