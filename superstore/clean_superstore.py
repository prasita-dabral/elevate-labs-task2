import pandas as pd

df = pd.read_csv("Sample - Superstore.csv", encoding="cp1252", dtype={"Postal Code": str})

df.columns = df.columns.str.lower().str.replace(r"[ -]", "_", regex=True)

# Remove non-breaking, double and edge spaces
for col in df.columns:
    if pd.api.types.is_string_dtype(df[col]):
        df[col] = df[col].str.replace(r"\s+", " ", regex=True).str.strip()

# Restore leading zeros
df["postal_code"] = df["postal_code"].str.zfill(5)

for col in ["order_date", "ship_date"]:
    df[col] = pd.to_datetime(df[col], format="%m/%d/%Y")

# Same record entered twice (only row_id differs)
df = df.drop_duplicates(subset=df.columns.drop("row_id"))

df.to_csv("superstore_cleaned.csv", index=False, encoding="utf-8-sig", date_format="%Y-%m-%d")
