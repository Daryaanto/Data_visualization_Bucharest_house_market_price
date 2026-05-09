import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("bucuresti_apartamente_curatat.csv")

print(df.head())

sector_price_m2 = df.groupby("sector")["price_per_m2_eur"].mean().reset_index()
sector_price_m2 = sector_price_m2.sort_values(by="price_per_m2_eur", ascending=False)

plt.figure(figsize=(10, 6))
plt.bar(sector_price_m2["sector"], sector_price_m2["price_per_m2_eur"])
plt.title("Prețul mediu pe metru pătrat în funcție de sector")
plt.xlabel("Sector")
plt.ylabel("Preț mediu / mp (euro)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# pret mediu total 

sector_price = df.groupby("sector")["price_eur"].mean().reset_index()
sector_price = sector_price.sort_values(by="price_eur", ascending=False)

plt.figure(figsize=(10, 6))
plt.bar(sector_price["sector"], sector_price["price_eur"])
plt.title("Prețul mediu al apartamentelor în funcție de sector")
plt.xlabel("Sector")
plt.ylabel("Preț mediu (euro)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# horizontal barchart

zone_price_m2 = df.groupby("zone").agg(
    avg_price_per_m2=("price_per_m2_eur", "mean"),
    number_of_listings=("price_eur", "count")
).reset_index()

zone_price_m2 = zone_price_m2[zone_price_m2["number_of_listings"] >= 2]

top_zones = zone_price_m2.sort_values(
    by="avg_price_per_m2", ascending=False
).head(10)

plt.figure(figsize=(10, 6))
plt.barh(top_zones["zone"], top_zones["avg_price_per_m2"])
plt.title("Top 10 zone după prețul mediu pe metru pătrat")
plt.xlabel("Preț mediu / mp (euro)")
plt.ylabel("Zonă")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

#scatter plot

plt.figure(figsize=(10, 6))
plt.scatter(df["surface_mp"], df["price_eur"])
plt.title("Relația dintre suprafață și prețul apartamentului")
plt.xlabel("Suprafață (mp)")
plt.ylabel("Preț (euro)")
plt.tight_layout()
plt.show()

#histograma

plt.figure(figsize=(10, 6))
plt.hist(df["price_eur"], bins=20)
plt.title("Distribuția prețurilor apartamentelor")
plt.xlabel("Preț (euro)")
plt.ylabel("Număr de apartamente")
plt.tight_layout()
plt.show()

#boxplot pe sector

plt.figure(figsize=(10, 6))
df.boxplot(column="price_eur", by="sector")
plt.title("Distribuția prețurilor apartamentelor pe sector")
plt.suptitle("")
plt.xlabel("Sector")
plt.ylabel("Preț (euro)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

#pret mediu pe nr de camere 

rooms_price = df.groupby("rooms")["price_eur"].mean().reset_index()

plt.figure(figsize=(8, 5))
plt.bar(rooms_price["rooms"], rooms_price["price_eur"])
plt.title("Prețul mediu al apartamentelor în funcție de numărul de camere")
plt.xlabel("Număr de camere")
plt.ylabel("Preț mediu (euro)")
plt.tight_layout()
plt.show()

#dist pe sectoare

sector_counts = df["sector"].value_counts()

plt.figure(figsize=(8, 8))
plt.pie(sector_counts, labels=sector_counts.index, autopct="%1.1f%%")
plt.title("Distribuția anunțurilor pe sectoare")
plt.tight_layout()
plt.show()