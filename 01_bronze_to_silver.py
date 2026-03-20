import pandas as pd

file_path = "data_bronze/stromprisersorlandeteurognoksone2.csv"
# Read the CSV file into a DataFrame

df = pd.read_csv(file_path)

df["zone"] = "NO2"
#print(df.columns)

max_position = df["position"].max()

df["hour"] = ((df["position"] - 1) * 24 / max_position).astype(int)

print(df[["position","hour"]].head(12))

hourly_prices = df.groupby("hour")["price.amount.KWh.NOK.KR"].mean()
#print(hourly_prices)

#print(df.head(10))

df_silver = df[["zone", "position", "hour", "price.amount.KWh.NOK.KR"]].copy()

df_silver.rename(
    columns={"price.amount.KWh.NOK.KR": "price_nok_per_kwh"},
    inplace=True
)

print(df_silver.head())

df_silver.to_csv("data_silver/energy_prices_silver_NO2.csv", index=False)

print("✅ Silver file saved successfully!")