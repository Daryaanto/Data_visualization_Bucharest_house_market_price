import pandas as pd

df = pd.read_csv("dataset_imobiliare.csv")

print(df.head())

print(df.shape)

print(df.info())

print(df.isnull().sum())

columns_needed = [
    "sector",
    "zone",
    "property_type",
    "rooms",
    "surface_mp",
    "floor",
    "construction_status",
    "price_eur",
    "plus_tva",
    "price_per_m2_eur"
]

df = df[columns_needed]

df = df.dropna(subset=["price_eur", "surface_mp", "rooms", "sector", "zone"])

df = df[df["price_eur"] > 0]
df = df[df["surface_mp"] > 0]
df = df[df["rooms"] > 0]

df["price_per_m2_eur"] = (df["price_eur"] / df["surface_mp"]).round(2)

df["rooms"] = df["rooms"].astype(int)
df["sector"] = df["sector"].astype("category")
df["zone"] = df["zone"].astype("category")

general_stats = df[["price_eur", "surface_mp", "price_per_m2_eur"]].describe()
print(general_stats)

sector_stats = df.groupby("sector").agg(
    avg_price_eur=("price_eur", "mean"),
    median_price_eur=("price_eur", "median"),
    avg_price_per_m2=("price_per_m2_eur", "mean"),
    number_of_listings=("price_eur", "count")
).reset_index()

print(sector_stats)

zone_stats = df.groupby("zone").agg(
    avg_price_eur=("price_eur", "mean"),
    avg_price_per_m2=("price_per_m2_eur", "mean"),
    number_of_listings=("price_eur", "count")
).reset_index()

zone_stats = zone_stats.sort_values(by="avg_price_per_m2", ascending=False)

print(zone_stats.head(10))

rooms_stats = df.groupby("rooms").agg(
    avg_price_eur=("price_eur", "mean"),
    avg_surface_mp=("surface_mp", "mean"),
    avg_price_per_m2=("price_per_m2_eur", "mean"),
    number_of_listings=("price_eur", "count")
).reset_index()

print(rooms_stats)

df.to_csv("bucuresti_apartamente_curatat.csv", index=False, encoding="utf-8-sig")