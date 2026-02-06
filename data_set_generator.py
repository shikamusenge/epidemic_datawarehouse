import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# -----------------------------
# Reproducibility
# -----------------------------
np.random.seed(42)

# -----------------------------
# Configuration
# -----------------------------
NUM_ROWS = 10_000
OUTPUT_FILE = "raw_global_epidemic_data.csv"
START_DATE = datetime(2020, 1, 1)

# -----------------------------
# Reference Dictionaries
# -----------------------------
diseases = [
    "COVID-19", "Ebola", "Cholera", "Influenza",
    "Dengue", "Malaria", "Measles"
]

locations = [
    ("Rwanda", "Africa", 13_000_000),
    ("Kenya", "Africa", 54_000_000),
    ("Nigeria", "Africa", 223_000_000),
    ("Germany", "Europe", 83_000_000),
    ("France", "Europe", 65_000_000),
    ("USA", "North America", 331_000_000),
    ("Brazil", "South America", 215_000_000),
    ("India", "Asia", 1_428_000_000),
    ("China", "Asia", 1_412_000_000),
    ("Australia", "Oceania", 26_000_000)
]

sources = ["WHO", "CDC", "ECDC", "Ministry of Health"]

# -----------------------------
# Generate Dates
# -----------------------------
dates = [START_DATE + timedelta(days=i) for i in range(NUM_ROWS)]

# -----------------------------
# Generate Base Columns
# -----------------------------
df = pd.DataFrame({
    "report_date": dates,
    "disease": np.random.choice(diseases, NUM_ROWS),
    "location_idx": np.random.randint(0, len(locations), NUM_ROWS),
    "data_source": np.random.choice(sources, NUM_ROWS)
})

# Convert report_date to datetime type
df["report_date"] = pd.to_datetime(df["report_date"])

# -----------------------------
# Expand Location Fields
# -----------------------------
df["country"] = df["location_idx"].apply(lambda x: locations[x][0])
df["region"] = df["location_idx"].apply(lambda x: locations[x][1])
df["population"] = df["location_idx"].apply(lambda x: locations[x][2])
df.drop(columns=["location_idx"], inplace=True)

# -----------------------------
# Date Attributes
# -----------------------------
df["year"] = df["report_date"].dt.year

# -----------------------------
# Epidemiological Metrics
# -----------------------------
df["new_cases"] = np.random.poisson(lam=50, size=NUM_ROWS)
df["new_deaths"] = np.random.binomial(df["new_cases"], 0.02)
df["new_recovered"] = np.random.binomial(df["new_cases"], 0.8)

df["tests_conducted"] = df["new_cases"] * np.random.randint(5, 20, NUM_ROWS)

# -----------------------------
# Cumulative Metrics (by disease & country)
# -----------------------------
df.sort_values(["country", "disease", "report_date"], inplace=True)

df["total_cases"] = df.groupby(["country", "disease"])["new_cases"].cumsum()
df["total_deaths"] = df.groupby(["country", "disease"])["new_deaths"].cumsum()
df["total_recovered"] = df.groupby(["country", "disease"])["new_recovered"].cumsum()

# -----------------------------
# Derived Indicators
# -----------------------------
df["positivity_rate"] = (
    df["new_cases"] / df["tests_conducted"]
).round(4)

# -----------------------------
# Final Ordering
# -----------------------------
df = df[
    [
        "report_date", "year", "disease",
        "country", "region", "population",
        "new_cases", "total_cases",
        "new_deaths", "total_deaths",
        "new_recovered", "total_recovered",
        "tests_conducted", "positivity_rate",
        "data_source"
    ]
]

# -----------------------------
# Save Dataset
# -----------------------------
df.to_csv(OUTPUT_FILE, index=False)

# -----------------------------
# Validation Summary
# -----------------------------
print(f"✅ Raw epidemic dataset generated")
print(f"Rows: {len(df):,}")
print(f"Date range: {df['report_date'].min()} → {df['report_date'].max()}")
print(f"Unique countries: {df['country'].nunique()}")
print(f"Unique diseases: {df['disease'].nunique()}")
print(f"Saved as: {OUTPUT_FILE}")

df.head()
